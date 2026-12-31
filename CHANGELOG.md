# Changelog

## Unreleased

## 0.2.3 - 2026-12-31

LSP-carve bundles carve-lsp 0.2.5 with the Carve 0.2.4 engine, and its settings use the current LSP option name.

### Breaking

- Eight style lint rules, such as `plus-attach`, are off until `carve.severities` names them (#54).
- At most 1,000 includes expand in one document. A higher `carve.includes.maxResolverCalls` counts as 1,000 (#54).
- A relative `carve.includes.includeRoot` now takes effect, and includes outside it are refused (#54).

### Fixes

- The default settings, schema and guide use `initialization_options`, so following the guide no longer gives a deprecation warning. `initializationOptions` in your own settings still works (#53).
- Exporting to Markdown or HTML again replaces unsaved text in the open target file (#54).
- Rename declines a name that is already taken (#54).
- The settings schema shows the real include limits (#53, #54).
- The guide corrects `+` lines, command names, the `alt+enter` key and the settings ignored in `.carverc.json` (#51, #52, #54).

### Improvements

- Code actions insert, delete and move table rows and columns, align a column and sort rows by a column (#54).
- The separator row of a pasted Markdown table is reported (#54).
- The guide lists `carve.lint.upgrade` and `carve.render.headingShift` (#53).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.2.2...0.2.3

## 0.2.2 - 2026-12-15

Sublime’s bundled language server now runs carve-lsp 0.2.2, built on Carve 0.2.2 (#50).

### Fixes

- Markdown export keeps a literal exclamation mark before a link so the link stays a link instead of becoming an image (#50).
- Upgrading a Carve 0.1 document preserves the meaning of arrow and comparison sequences such as `>>=` (#50).

### Improvements

- When the editor sends file rename requests, the server can update relative links, image paths, and includes across indexed documents after a file or folder moves (#50).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.2.1...0.2.2

## 0.2.1 - 2026-12-12

Sublime now bundles the published Carve LSP 0.2.1 server and Carve 0.2.1 engine.

### Fixes

- Fresh installs keep *Export as Markdown* working by pairing the server with its compatible Carve engine (#48, #49).
- The 0.2.1 server pin restores the exact `<==>` arrow and leaves `<=>` literal in previews (#49, markup-carve/carve-lsp#707).

### Improvements

- The bundled server adds navigation for `:cite[...]` keys and list nesting code actions (#49, markup-carve/carve-lsp#708, markup-carve/carve-lsp#695).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.2.0...0.2.1

## 0.2.0 - 2026-12-04

Sublime now bundles the Carve 0.2 build of carve-lsp.

### Breaking

- Bundles the Carve 0.2 build of carve-lsp. Diagnostics use the 0.2 lint ids; update any `carve.severities` key that names an old id (#24, #25).
- The bundled server needs Node 22 or later (#26).

### Improvements

- The bundled server understands glued div names and leaf extension lines, and the settings schema now exposes upgrade lint and heading shift (#42).
- *Export as Markdown* writes a `.md` file through the Carve 0.2 `markdown` writer (#26).
- The default settings set `initializationOptions.carve.pdfExportCommand`, so *Export as PDF* stays available with the newer server (#24).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.1.8...0.2.0


## 0.1.8

Sublime now bundles carve-lsp 0.1.17, so the language server no longer keeps a CPU core busy in large workspaces.

### Fixes

- Position lookups no longer slow down with file size, so startup indexing and links, highlights and selection ranges in large documents are fast again (#35, markup-carve/carve-lsp#668).
- Workspace diagnostics are reported once and then only when something changes, so a client that re-requests them right away no longer drives the server at full CPU, and a deleted file's warnings are cleared (#35, markup-carve/carve-lsp#668).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.1.7...0.1.8

## 0.1.7

Sublime now bundles carve-lsp 0.1.16, including the carve-js 0.1.16 engine of the Carve 0.1.14 wave.

### Improvements

- The bundled language server follows the Carve 0.1.14 readings: braced cell alignment (`|={>}`) with a quick fix for the deprecated `|=>` prefix, and the renamed lint rules (`table-marker-run-padding`; `raw-block-syntax` retired) (#20).
- *Export as PDF* joins the export code actions; the settings schema adds `carve.pdf.crv2pdfPath` and `carve.pdf.browserPath` (#23).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.1.6...0.1.7

## 0.1.6

Sublime now bundles carve-lsp 0.1.15, including the carve-js 0.1.15 engine.

### Improvements

- The bundled language server follows the latest published Carve parsing and task-state behavior (#17).

**Full Changelog**: https://github.com/markup-carve/sublime-carve-lsp/compare/0.1.5...0.1.6

## 0.1.5

- Bundle carve-lsp 0.1.14 (from 0.1.12), whose engine is carve-js 0.1.13 (#14).
  Diagnostics follow the 0.1.11 spec (continuation markers, CSV/TSV table
  fences, include regions), lint covers included files, and new quick fixes
  and table conversion actions are available.
- Document the server's `carve` settings and `carve.includes.*` in the
  settings schema and README (#14).
- Expose `initializationOptions.workspaceTrusted`, off by default, so includes
  can be turned on in Sublime Text (#14).
- Require Node 20, as the bundled engine declares (#14).

## 0.1.4

- Bundle carve-lsp 0.1.12 (from 0.1.9), whose engine is carve-js 0.1.11
  (#12, #13). Headings, folds and semantic tokens reach blocks inside list items,
  definitions and footnote bodies, footnote navigation and rename work
  against the 0.1.11 engine, and diagnostics keep their range after an emoji
  on the line. The server keeps running when the editor refuses one of its
  capability registrations, and Enter after a `:::` or code fence opener
  leaves the cursor on the new body line.

## 0.1.3

- Bundle carve-lsp 0.1.9, whose engine resolves to carve-js 0.1.10 instead of
  0.1.7. Names now compare case exactly, so a cross-reference whose case does
  not match its target is reported: `</#plan>` against a heading written
  `{#Plan}` draws a `broken-crossref` where the previous server reported
  nothing at all and the reference silently pointed at the differently-cased
  heading.

## 0.1.2

- Bundle carve-lsp 0.1.7, five releases on from the 0.1.2 this package shipped
  before 0.1.1 was cut. It brings include resolution (definition, completion and
  diagnostics on a `{{ path }}` directive, on a `@lines` range and on a named
  section), crossrefs that resolve across an include, workspace intelligence,
  pull diagnostics, colon-fence tooling and safe fixes. The engine underneath it
  moves from carve-js 0.1.3 to 0.1.7.

## 0.1.1

- Menu: only extend the LSP > Servers submenu, dropping the duplicate top-level
  entry, to match the other `LSP-*` packages.
- Expose a `server_path` setting (default `auto`) so a locally installed server
  can be used instead of the managed one; documented in the settings schema.
- Ship `language-server/package-lock.json` in the release archive for
  consistent dependency installs.
- Enable Renovate to auto-bump the bundled `@markup-carve/carve-lsp` server.
- README: recommend `Preferences: LSP Key Bindings` for adding keybindings.

## 0.1.0

- Initial package: runs [carve-lsp](https://github.com/markup-carve/carve-lsp)
  for `.crv` documents, installed through `lsp_utils` with a managed Node
  runtime. Brings diagnostics, code actions, hover, document symbols, go-to
  definition, find references, rename, formatting, folding, and completion to
  Sublime Text.
