import assert from 'node:assert/strict';
import { test } from 'node:test';
import { previewHtml, previewMarkdown } from '../node_modules/@markup-carve/carve-lsp/dist/preview.js';

test('the pinned server exports Carve 0.2 as Markdown', () => {
  assert.equal(previewMarkdown('= Title\n\n/em/ and *strong*\n'), '# Title\n\n*em* and **strong**\n');
});

test('the published Carve engine renders the Sublime preview sample', () => {
  const source = [
    '= A heading',
    '',
    '|= Name |= Qty |',
    '| Apple | 2 |',
    '',
    '--> <==> <=>',
    '',
    '```js',
    'const answer = 42;',
    '```',
    '',
  ].join('\n');
  const html = previewHtml(source);

  assert.match(html, /<section id="A-heading">\s*<h1>A heading<\/h1>/);
  assert.match(html, /<th scope="col">Name<\/th><th scope="col">Qty<\/th>/);
  assert.match(html, /<td>Apple<\/td><td>2<\/td>/);
  assert.match(html, /<p>→ ⇔ &lt;=&gt;<\/p>/);
  assert.match(html, /<code class="language-js">const answer = 42;/);
});
