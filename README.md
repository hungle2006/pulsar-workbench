# Pulsar Workbench

<p align="center"><img src="assets/pulsar.png" width="120" alt="Pulsar Workbench"></p>

[![Windows preview build](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml/badge.svg)](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml) · [Apache-2.0](LICENSE)

**Give ChatGPT a practical workspace on Windows, while you stay in control.**

[Install guide](docs/QUICKSTART.md) · [Connect to ChatGPT](docs/CHATGPT.md) · [Releases](https://github.com/hungle2006/pulsar-workbench/releases) · [Contribute](CONTRIBUTING.md)

Pulsar Workbench is an open-source public edition of the independently maintained Pulse desktop bridge. It brings AI-assisted background tasks and locally approved desktop interaction together through the Model Context Protocol (MCP).

> **Distribution status: developer preview source.** The source is available under Apache-2.0, and a Windows build workflow is provided. An installer is not yet verified or published. Do not install third-party copies claiming to be this release.

![Illustrated interface concept](docs/interface.svg)

## Intended capabilities

- Run read-only diagnostics and approved-project checks locally instead of requiring one network round trip per operation.
- Discover available engines and bounded task profiles through MCP.
- Use one visible desktop control panel with an explicit Stop control.
- Use your own private connector and credentials, with local approval for sensitive actions.
- Download approved public files to a verified local inbox, without executing them.

The public source is a separate, sanitized edition. Its local stdio fixture exposes 108 tools and two reviewed background profiles. The public Windows build requires its own acceptance run. The public edition will not contain the remote source-update, source-review, or rollback tools. It will not contain the original operator's configurations, credentials, project paths, or private data.

## Installation

1. Visit [Releases](https://github.com/hungle2006/pulsar-workbench/releases).
2. Once an official release is published, download the Windows installer and its SHA-256 checksum from the same release, using the exact version.
3. Verify the checksum and the publisher signature where present, then open the installer. Approve only the permissions you expect.
4. Follow the illustrated [setup guide](docs/QUICKSTART.md), then [connect Pulsar to ChatGPT](docs/CHATGPT.md) to create your own connector and start a local session.

A small version-pinned [download helper](docs/Get-Pulsar.ps1) is included for users who prefer PowerShell. It requires the published version and expected SHA-256, downloads only from this project's release path, verifies the resulting file, and does not execute it. It is not an installer or an automatic updater.

## How it works

![Architecture](docs/architecture.svg)

The AI host connects to a private MCP transport, which delegates fixed, scoped operations to a local engine. Desktop actions remain separately consented and visibly controlled by the machine owner. An MCP connection is not unrestricted access to Windows. The current transport is request/response; the public edition does not promise continuous video streaming or independent multi-client sessions until those are tested.

## Source and licensing

The Pulsar Workbench implementation is open source under [Apache-2.0](LICENSE). The adapted native engine is based on DeskDive, retaining upstream copyright and license materials under [licenses/](licenses/) and [NOTICE](NOTICE). Third-party components remain under their own licenses. The project is independent; no OpenAI or third-party endorsement is implied.

Source: [Python MCP engine](src/bridge/), [native Rust patch](src/native/), [Windows launcher](src/launcher/). See [BUILD.md](docs/BUILD.md) for build, test, and release boundaries.

For reporting vulnerabilities, see [SECURITY.md](SECURITY.md). Never post API keys, tunnel credentials, personal screenshots, or private workspace files in a public issue.
