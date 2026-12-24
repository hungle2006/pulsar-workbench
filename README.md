# Pulsar Workbench

**20-second real Windows demo**

![Pulsar Workbench actual Preview 2 Windows demonstration](docs/demo-preview-2.gif)

*Recorded on Windows cloud using the native Island and local read-only MCP smoke test. No private account, real ChatGPT tunnel, or desktop control was exercised.*

[![Windows preview build](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml/badge.svg)](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml) · [Apache-2.0](LICENSE)

**Give ChatGPT a practical Windows workspace. Keep your mouse, your files, and your approval in your hands.**

[Download Windows x64 preview (28 MB)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.3/PulsarWorkbenchSetup-0.1.0-preview.3.exe) · [Release notes & checksums](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3)

[New to Pulsar? Start here](docs/NEW_USER_FAQ.md) · [Install guide](docs/QUICKSTART.md) · [Connect to ChatGPT](docs/CHATGPT.md) · [Releases](https://github.com/hungle2006/pulsar-workbench/releases) · [Contribute](CONTRIBUTING.md)

Pulsar Workbench is an open-source Windows workbench for Model Context Protocol (MCP) clients such as ChatGPT. It combines local background tasks, approved desktop interaction, and a compact, visible control panel in one per-user installation.

> **Developer preview v0.1.0-preview.3:** Windows build, per-user installation, no-account local trial, and local MCP smoke tests passed. The installer is unsigned. Real ChatGPT tunnel and interactive desktop sessions have not yet been tested on this public release.

## What can Pulsar do for ChatGPT?

Without a connector, ChatGPT can give advice about your PC, but it cannot automatically inspect or operate your local Windows applications. Pulsar makes a supported set of local tools available inside an authorized ChatGPT conversation. Describe what you want in ordinary language; no terminal commands are needed for these requests.

| Ask ChatGPT in your own words | What Pulsar does locally |
|---|---|
| "How much memory and disk space do I have left?" | Reads actual system diagnostics, without touching your mouse. |
| "Check my approved project and tell me which branch I'm on." | Inspects the approved project and returns bounded read-only results. |
| "Check the computer's health in the background." | Runs a fixed local workflow and returns progress and results without waiting for a new model decision after each step. |
| "Download this supported official release to my inbox." | With local approval, downloads a pinned, verified public file; never automatically executes it. |
| "Help me work in this app." | Requests a limited local desktop-control session for the selected application; you retain visible Stop and approval controls. |

**How it communicates:** Your prompt → ChatGPT → your private MCP connection → Pulsar on Windows → local tool result back into the same chat.

This lets ChatGPT reason from local results instead of relying only on manually copied text or repeated screenshots. It is a request/response bridge, not a new AI model or a continuous live video feed. The public preview has verified the local MCP engine and offline trial; live ChatGPT connection and interactive desktop workflows still need end-to-end validation on your own supported setup.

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

The public source is a separate, sanitized edition. The Windows CI run verified 108 MCP tools, two reviewed background profiles, and no remote source-update tools. The public release does not include the original operator's configurations, credentials, project paths, or private data. [View the successful Windows build](https://github.com/hungle2006/pulsar-workbench/actions/runs/51562907953).

## Installation

**No coding or account required for the local trial.** Install, open the Island, select **Try / Tools → Try locally (no account)**. See real CPU, RAM, free install-drive space and the loaded MCP tool count. This first trial does not access the Internet, call an AI model, capture the screen or grant desktop control. Then optionally connect ChatGPT. If you're new, read the [plain-English FAQ](docs/NEW_USER_FAQ.md) or [ask for setup help](https://github.com/hungle2006/pulsar-workbench/issues/new/choose).

1. Download the [official Windows x64 developer preview](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.3/PulsarWorkbenchSetup-0.1.0-preview.3.exe).
2. Compare its SHA-256 with the [published checksum](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3).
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
