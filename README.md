# sublime-carve-lsp

[![CI](https://img.shields.io/github/actions/workflow/status/markup-carve/sublime-carve-lsp/ci.yml?branch=main&label=CI)](https://github.com/markup-carve/sublime-carve-lsp/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/markup-carve/sublime-carve-lsp)](https://github.com/markup-carve/sublime-carve-lsp/releases/latest)
[![Package Control](https://img.shields.io/packagecontrol/dt/LSP-carve)](https://packagecontrol.io/packages/LSP-carve)
[![License](https://img.shields.io/github/license/markup-carve/sublime-carve-lsp)](LICENSE)

Language server integration for Carve in Sublime Text through `carve-lsp`. This package installs as **LSP-carve** and follows the server version managed by `lsp_utils`. See the [Carve documentation](https://markup-carve.github.io/carve/) for the markup language.

This release supports Carve 0.2; the [guide](docs/guide.md#carve-02) lists what changed.

## Features

- Diagnostics, completion, and code actions.
- Navigation, rename, formatting, and folding.

## Install

Install **LSP**, **LSP-carve**, and **Carve** through Package Control.

## Usage

Open a `.crv` file and run `LSP: Goto Definition` from the command palette.

## Documentation

- [Carve documentation](https://markup-carve.github.io/carve/)
- [Setup and full guide](docs/guide.md)
- [Documentation index](docs/README.md)
