# Pulsar Workbench

<p align="center"><img src="assets/pulsar.png" width="120" alt="Pulsar Workbench"></p>

[![Windows preview build](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml/badge.svg)](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml) · [Apache-2.0](LICENSE)

**Give ChatGPT a practical Windows workspace. Keep your mouse, your files, and your approval in your hands.**

[Download Windows x64 preview (28 MB)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbenchSetup-0.1.0-preview.2.exe) · [Release notes & checksums](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.2)

[New to Pulsar? Start here](docs/NEW_USER_FAQ.md) · [Install guide](docs/QUICKSTART.md) · [Connect to ChatGPT](docs/CHATGPT.md) · [Releases](https://github.com/hungle2006/pulsar-workbench/releases) · [Contribute](CONTRIBUTING.md)

Pulsar Workbench is an open-source Windows workbench for Model Context Protocol (MCP) clients such as ChatGPT. It combines local background tasks, approved desktop interaction, and a compact, visible control panel in one per-user installation.

> **Developer preview v0.1.0-preview.2:** Windows build, per-user installation, and local MCP smoke tests passed. The installer is unsigned. Real ChatGPT tunnel and interactive desktop sessions have not yet been tested on this public release.

## Watch Pulsar in action (20 seconds)

[![Actual Windows cloud recording — click to download the 20-second MP4](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbench-Preview-2-Actual-UI.png)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbench-Preview-2-Demo.mp4)

[▶ Watch/download the actual Preview 2 demo](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbench-Preview-2-Demo.mp4) · [Recording test run](https://github.com/hungle2006/pulsar-workbench/actions/runs/51562609105)

Recorded on a clean cloud Windows PC: native Island, local connection confirmation, and a read-only MCP smoke test. No private account, real ChatGPT tunnel or desktop control was exercised. [Interface concept](docs/interface.svg).

## Inside Pulsar: three languages, one app

| Language | Role | Source |
|---|---|---|
| **Rust** | Native Island UI, desktop controller, local safety and connection logic | [Complete Rust engine](src/native/engine/) · [Provenance](src/native/README.md) |
| **Python** | MCP server and 108 locally scoped tools | [MCP bridge](src/bridge/) |
| **Go** | Single Windows GUI launcher | [Launcher](src/launcher/) |

The complete Rust tree is now included for transparent review. Its baseline is the pinned DeskDive derivative plus the reviewed Pulsar patch used for Preview 1, followed by tracked Pulsar branding changes, not a claim that the Python MCP bridge has been rewritten in Rust. The exact upstream license and attribution remain intact.

## Intended capabilities

- Run read-only diagnostics and approved-project checks locally instead of requiring one network round trip per operation.
- Discover available engines and bounded task profiles through MCP.
- Use one visible desktop control panel with an explicit Stop control.
- Use your own private connector and credentials, with local approval for sensitive actions.
- Download approved public files to a verified local inbox, without executing them.

The public source is a separate, sanitized edition. The Windows CI run verified 108 MCP tools, two reviewed background profiles, and no remote source-update tools. The public release does not include the original operator's configurations, credentials, project paths, or private data. [View the successful Windows build](https://github.com/hungle2006/pulsar-workbench/actions/runs/51560102390).

## Installation

**No coding required.** You can open Pulsar before setting up a ChatGPT connection. If you're new, read the [plain-English FAQ](docs/NEW_USER_FAQ.md) or [ask for setup help](https://github.com/hungle2006/pulsar-workbench/issues/new/choose).

1. Download the [official Windows x64 developer preview](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbenchSetup-0.1.0-preview.2.exe).
2. Compare its SHA-256 with the [published checksum](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.2).
3. The preview is unsigned; review it carefully before opening it. Do not disable Windows security. The installer is per-user and requires no administrator privileges.
4. Follow the illustrated [setup guide](docs/QUICKSTART.md), then [connect Pulsar to ChatGPT](docs/CHATGPT.md) to create your own connector and start a local session.

A small version-pinned [download helper](docs/Get-Pulsar.ps1) is included for users who prefer PowerShell. It requires the published version and expected SHA-256, downloads only from this project's release path, verifies the resulting file, and does not execute it. It is not an installer or an automatic updater.

## Your first useful task

After connecting your own private tunnel, ask ChatGPT: **“Check the local computer’s memory and disk space, without touching my mouse or keyboard.”** Start with a read-only task; desktop interaction requires a separate local approval. If you find an issue, report the version and a redacted screenshot in [Issues](https://github.com/hungle2006/pulsar-workbench/issues). Contributions and honest feedback are welcome.

## How it works

![Architecture](docs/architecture.svg)

The AI host connects to a private MCP transport, which delegates fixed, scoped operations to a local engine. Desktop actions remain separately consented and visibly controlled by the machine owner. An MCP connection is not unrestricted access to Windows. The current transport is request/response; the public edition does not promise continuous video streaming or independent multi-client sessions until those are tested.

## Source and licensing

The Pulsar Workbench implementation is open source under [Apache-2.0](LICENSE). The adapted native engine is based on DeskDive, retaining upstream copyright and license materials under [licenses/](licenses/) and [NOTICE](NOTICE). Third-party components remain under their own licenses. The project is independent; no OpenAI or third-party endorsement is implied.

Source: [Python MCP engine](src/bridge/), [complete native Rust source](src/native/engine/), [Windows launcher](src/launcher/). See [BUILD.md](docs/BUILD.md) for build, test, and release boundaries.

For reporting vulnerabilities, see [SECURITY.md](SECURITY.md). Never post API keys, tunnel credentials, personal screenshots, or private workspace files in a public issue.
