"""Start the installed carve-lsp over stdio and check what LSP-carve relies on.

Usage: handshake.py [path to server.js]
"""
import json
import subprocess
import sys
import threading

DEFAULT_SERVER = 'language-server/node_modules/@markup-carve/carve-lsp/dist/server.js'
TIMEOUT = 30

# The `carve: 0.1` frontmatter turns on upgrade mode, which reports `deprecated-*`.
UPGRADE = ('file:///ci.crv', '---\ncarve: 0.1\n---\n# Title\n\n**markdown bold**\n\n'
           '|=> Price |= Name |\n| 1 | a |\n\n- item\n+\n  more\n')
GLUED = ('file:///late.crv', ':::note\nBody.\n:::\n\n::youtube[abc]{width=640}\n')
EXPECTED = ('markdown-strong-double-star', 'deprecated-cell-alignment', 'deprecated-continuation-marker')


def send(server, method, params, request_id=None):
    message = {'jsonrpc': '2.0', 'method': method, 'params': params}
    if request_id is not None:
        message['id'] = request_id
    body = json.dumps(message).encode()
    server.stdin.write(b'Content-Length: %d\r\n\r\n' % len(body) + body)
    server.stdin.flush()


def receive(server):
    """Return the next message, or None once the server has exited."""
    size = 0
    while True:
        line = server.stdout.readline()
        if not line:
            return None
        if line == b'\r\n':
            return json.loads(server.stdout.read(size))
        name, _, value = line.partition(b':')
        if name.lower() == b'content-length':
            size = int(value)


def exchange(server):
    """Return the initialize result and the diagnostics of both documents."""
    send(server, 'initialize', {
        'processId': None, 'rootUri': None, 'capabilities': {},
        # The opt-in LSP-carve.sublime-settings sends by default.
        'initializationOptions': {'carve': {'pdfExportCommand': True}},
    }, request_id=1)
    result, diagnostics = None, {}
    while result is None or not {UPGRADE[0], GLUED[0]} <= diagnostics.keys():
        message = receive(server)
        if message is None:
            break
        if message.get('id') == 1 and 'method' not in message:
            result = message.get('result') or {}
            send(server, 'initialized', {})
            for uri, text in (UPGRADE, GLUED):
                send(server, 'textDocument/didOpen', {'textDocument': {
                    'uri': uri, 'languageId': 'carve', 'version': 1, 'text': text,
                }})
        elif message.get('method') == 'textDocument/publishDiagnostics':
            diagnostics[message['params']['uri']] = message['params']['diagnostics']
    return result, diagnostics


def find_problems(result, diagnostics):
    problems = []
    capabilities = (result or {}).get('capabilities')
    if not capabilities:
        problems.append('no capabilities in the initialize response')
    elif 'carve.exportPdf' not in capabilities.get('executeCommandProvider', {}).get('commands', []):
        problems.append('carve.exportPdf not advertised despite the pdfExportCommand opt-in')
    for uri, _ in (UPGRADE, GLUED):
        if uri not in diagnostics:
            problems.append('no diagnostics published for %s' % uri)
    if UPGRADE[0] in diagnostics:
        codes = {finding.get('code') for finding in diagnostics[UPGRADE[0]]}
        problems += ['expected diagnostic %s not reported' % code for code in EXPECTED if code not in codes]
    for finding in diagnostics.get(GLUED[0], []):
        if finding.get('code') in ('block-marker-as-text', 'unclosed-container-fence'):
            problems.append('glued div `:::note` reported as %s' % finding['code'])
        elif finding['range']['start']['line'] == 4:
            problems.append('leaf extension line reported as %s' % finding.get('code'))
    return problems


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SERVER
    # stderr goes to the job log; a pipe nobody reads could fill and block the server.
    server = subprocess.Popen(['node', path, '--stdio'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    timer = threading.Timer(TIMEOUT, server.kill)
    timer.start()
    try:
        problems = find_problems(*exchange(server))
    finally:
        timer.cancel()
        server.kill()
        server.wait()
    if problems:
        sys.exit('FAILED: ' + '; '.join(problems))
    print('server handshake ok, diagnostics published')


if __name__ == '__main__':
    main()
