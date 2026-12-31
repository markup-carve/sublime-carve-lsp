# sublime-carve-lsp

Language-server support for the [Carve](https://github.com/markup-carve/carve)
markup language in Sublime Text, powered by
[carve-lsp](https://github.com/markup-carve/carve-lsp).

Syntax highlighting comes from
[sublime-carve](https://github.com/markup-carve/sublime-carve); this package
adds everything a language server provides on top of it.

## Carve 0.2

This release bundles carve-lsp 0.2.5 with the Carve 0.2.4 engine.
Install it from Package Control. What changes for a Sublime user:

- Diagnostics use the Carve 0.2 lint ids. Renamed rules keep their meaning
  under the new id, for example `duplicate-id` (was `duplicate-heading-id`).
  Update any `carve.severities` key that names an old id.
- Opt-in 0.2 rules, such as `djot-plus-bullet`, stay off until
  `carve.severities` names them with any value but `"off"`. The style rules are
  opt-in too: `block-opener-overindented`, `fence-closer-indented`,
  `figure-group-single-panel`, `heading-marker-mixed`,
  `list-item-block-overindented`, `plus-attach`, `slash-emphasis-across-lines`
  and `table-column-arity`.
- A `+` alone on an unindented line directly below a list item or a quote
  attaches the block that starts on the next line to that item or quote
  (C2-B-240 to C2-B-253). It stays text if there is a blank line above or below
  it, or if the next line is indented. In an item that holds only a marker and
  `+`, an unindented paragraph or block on the next line becomes the content of
  the item.
  Write `\+` to keep a `+` literal. The "Escape the `+`" quick fix is gone.
- *Export as Markdown* writes a `.md` file beside the Carve source through the
  Carve 0.2 `markdown` writer (C2-W-001).
- *Export as PDF* needs the `initialization_options.carve.pdfExportCommand`
  opt-in, which this package's default settings turn on.

The full list of language changes is `spec/0.2/UPGRADING.md` in the
[Carve repository](https://github.com/markup-carve/carve/tree/main).

> **Names.** This repository is `sublime-carve-lsp`, but it installs as the
> package **`LSP-carve`** - Sublime's client packages are all named
> `LSP-<language>` (LSP-yaml, LSP-json, ...), which is how Package Control
> users find them. The same split already exists for the syntax package: the
> repo is `sublime-carve`, the package is `Carve`.
>
> Do not confuse this with [carve-lsp](https://github.com/markup-carve/carve-lsp),
> which is the **language server itself** (a TypeScript npm package used by
> VS Code, IntelliJ, Zed, and Neovim too). This repository is only the thin
> Sublime client that installs and launches it.

## Features

Advertised by carve-lsp and surfaced through the LSP package:

| Feature | What it gives you |
|---|---|
| **Diagnostics** | Markdown/Djot habits that silently produce wrong output - `**bold**` (Carve bold is a single `*`), `~~strike~~`, and with `carve.severities` also `+` bullets - plus unresolved references and other document problems |
| **Code actions** | Quick fixes for those diagnostics, *Align table*, table edits (insert, delete and move rows and columns, align a column, sort rows by a column), the 0.1 to 0.2 upgrade (and, with `carve.lint.upgrade`, single fixes such as rewriting a deprecated `\|=>` table alignment as `\|={>}`), CSV/TSV to pipe table and back, and *Export as Markdown / HTML / PDF* (see [Export](#export)) |
| **Document symbols** | Headings as an outline (`LSP: Goto Symbol`) |
| **Hover** | Explains the construct under the cursor |
| **Go to definition** | Jumps a `</#id>` cross-reference, a `[^footnote]`, or a `[link][ref]` to what it names |
| **Find references** | Every use of a heading id, footnote, or reference definition |
| **Rename** | Renames an id or label and every reference to it |
| **Formatting** | `carve fmt` through the standard LSP format command |
| **Folding** | Sections, containers, and fenced blocks |
| **Completion** | Triggered on `:`, `#`, `^`, `[`, `@`, `{`, `$`, including include paths, regions and options |
| **Inlay hints** | Generated heading ids, colon-fence closers, and a hint after a bare list marker |
| **Includes** | Diagnostics, go-to-definition and completion on `{{ path }}` directives, with lint findings from included files shown on the directive - off until enabled, see [Includes](#includes) |

Coloring stays with the syntax definition by default. carve-lsp also offers
semantic tokens, which LSP applies only when its `semantic_highlighting`
setting is on. Inlay hints likewise need LSP's `show_inlay_hints` setting.

## Install

1. Install [LSP](https://packagecontrol.io/packages/LSP),
   [LSP-carve](https://packagecontrol.io/packages/LSP-carve) and
   [Carve](https://packagecontrol.io/packages/Carve) from Package Control.
2. Open a `.crv` file.

The server itself is an npm package. `lsp_utils` installs it into this
plugin's storage directory and provides a Node runtime, so **no global Node
installation is required**.

## Keybindings

**LSP ships its keybindings commented out**, so `F12` and friends do nothing
until you enable them - this is LSP's default, not a problem with this package.
Every feature is available immediately from the command palette
(`LSP: Goto Definition`, `LSP: Find References`, `LSP: Rename Symbol`, ...).

To bind the common ones, run **Preferences: LSP Key Bindings** from the command
palette (it opens the same user key-bindings file on the right, with LSP's own
bindings for reference on the left) and add:

```json
[
	{
		"keys": ["f12"],
		"command": "lsp_symbol_definition",
		"args": {"side_by_side": false, "force_group": true, "fallback": false, "group": -1},
		"context": [
			{"key": "lsp.session_with_capability", "operand": "definitionProvider"},
			{"key": "auto_complete_visible", "operand": false}
		]
	},
	{
		"keys": ["f2"],
		"command": "lsp_symbol_rename",
		"context": [{"key": "lsp.session_with_capability", "operand": "renameProvider"}]
	}
]
```

The capability guard means each key keeps its normal behavior in files no
server handles. `shift+f12` (find references) is enabled by LSP out of the box.
Code actions have no default key: run **LSP: Code Action** from the command
palette or bind `lsp_code_actions`.

## Configuration

Open **Preferences > Package Settings > LSP > Servers > LSP-carve**, or run
**Preferences: LSP-carve Settings** from the command palette.

Server options go under `settings`, with dotted keys. Each key you set here
overrides the same key in the project's `.carverc.json`; anything you leave out
comes from that file, then from the server default. So leave `settings` empty
unless you want to override the project.

`carve.includes.*` and `carve.pdf.*` are the exception: the server reads them
only from your Sublime settings and ignores them in `.carverc.json`.

```jsonc
{
	"settings": {
		"carve.format.alignTables": true,
		"carve.severities": { "table-width-total": "error" },
	},
}
```

| Setting | Default | Meaning |
|---|---|---|
| `carve.platforms` | `[]` | Extra platform lint profiles (`"github"`) |
| `carve.extensions` | `[]` | Enabled extensions, for example `"semantic-span"` |
| `carve.inlayHints` | `true` | `false` turns all inlay hints off; `{ "bareListMarkers": false }` turns off one |
| `carve.exportActions` | `true` | Offer the *Export as Markdown / HTML / PDF* actions |
| `carve.formatter` | `"conservative"` | `"migration"` opts into whole-document canonical formatting |
| `carve.format.alignTables` | `false` | Align table cells when formatting |
| `carve.lint.upgrade` | `false` | Report Carve 0.1 spellings and offer their quick fixes. A document whose first line opens frontmatter with `carve: 0.1` gets them without it |
| `carve.render.headingShift` | `0` | Move every heading in the HTML preview and in the HTML and Markdown exports down by `0` to `5` levels |
| `carve.severities` | `{}` | Per-code severity: `"error"`, `"warning"`, `"information"`, `"hint"` or `"off"`; any value but `"off"` also turns an opt-in rule on |
| `carve.includes.*` | | See [Includes](#includes) |
| `carve.pdf.crv2pdfPath`, `carve.pdf.browserPath` | | See [Export](#export) |

Diagnostics keep the severity the engine gives them, so authoring hints show
as hints. The keys in `carve.severities` are lint rule ids: use
`table-marker-run-padding` (it replaces `table-alignment-run-padding`), and
drop `raw-block-syntax`, which is retired.

Keep these keys in `settings`, not in `initialization_options`, except
`carve.pdfExportCommand` (see [Export](#export)): once
`settings` holds any key, LSP sends it after startup and the server replaces
the `carve` options it got from `initialization_options` with it.

### Includes

carve-lsp resolves `{{ path }}` includes only in a workspace the client reports
as trusted. Sublime Text has no notion of workspace trust, so includes are off
until you turn them on, either by trusting the workspace:

```jsonc
{
	"initialization_options": { "workspaceTrusted": true },
}
```

or by enabling them outright with `"carve.includes.enabled": "on"` in
`settings`. Targets must stay inside the include root (the project folder, or
`carve.includes.includeRoot`), and remote targets are never fetched. A relative
`includeRoot` is resolved against the project folder. The server ignores one
that leaves that folder or names no directory in it.

`maxDepth`, `maxBytes` and `maxResolverCalls` can only lower the limits of 16
levels, 8 MiB and 1,000 includes. A higher value counts as the limit. The
settings schema describes all `carve.includes.*` keys, and so does the
[carve-lsp guide](https://github.com/markup-carve/carve-lsp/blob/main/docs/guide.md#include-settings).

### Export

The *Export as Markdown*, *Export as HTML* and *Export as PDF* code actions
write next to the source: `notes.crv` becomes `notes.md`, `notes.html` or
`notes.pdf`, replacing an existing file. Run them from **LSP: Source Action**
in the command palette. If the Markdown or HTML file is open with unsaved
changes, the export replaces those too.

The pinned Carve 0.2 engine provides the `markdown` writer (C2-W-001).

*Export as PDF* is a server command, which carve-lsp advertises only when the
client opts in at startup. This package's default settings opt in:

```jsonc
{
	"initialization_options": { "carve": { "pdfExportCommand": true } },
}
```

LSP merges `initialization_options` from your own settings into these defaults,
so setting another key there keeps the PDF action. To turn it off, set
`"carve": { "pdfExportCommand": false }`.

*Export as PDF* produces the PDF one of two ways:

1. With `crv2pdf` from [carve-pdf](https://github.com/markup-carve/carve-pdf),
   which gives the better page layout. The server looks for it on `PATH`;
   install it as the carve-pdf README describes.
2. Without it, the server renders HTML and prints it with an installed Chrome,
   Chromium or Edge in headless mode.

If neither is found, the action fails with a message naming both. To point the
server at a specific executable, set these keys in `settings`:

```jsonc
{
	"settings": {
		"carve.pdf.crv2pdfPath": "/path/to/crv2pdf",
		"carve.pdf.browserPath": "/path/to/chromium",
	},
}
```

LSP sends the dotted keys to the server as `{ "carve": { "pdf": { ... } } }`,
the shape carve-lsp reads. Neither tool is bundled with this package or with
carve-lsp. `"carve.exportActions": false` hides all three export actions.

## Relationship to the Carve package

| | [sublime-carve](https://github.com/markup-carve/sublime-carve) | LSP-carve |
|---|---|---|
| Syntax highlighting, embedded code languages | yes | no |
| Snippets, completions, build system | yes | no |
| Symbol outline | headings, from the syntax | headings, from the server |
| Cross-reference navigation | own command, single file | LSP go-to-definition and find-references |
| Formatting | runs the `carve` CLI directly | through the server |
| Diagnostics, hover, rename, code actions | no | yes |

The two are complementary: install both. sublime-carve works on its own; this
package needs it for the `text.carve` selector to match.
