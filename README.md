# Pulsar Workbench

**Bring ChatGPT to your Windows PC, without giving up control of your desktop.**

![Pulsar Workbench actual Preview 2 Windows demonstration](docs/demo-preview-2.gif)

*Real 20-second Windows cloud recording of Preview 2: native Island and local MCP checks. No live ChatGPT tunnel or desktop-control session was used.*

[![Windows preview build](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml/badge.svg)](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml) · [Apache-2.0](LICENSE) · Windows x64 · 108 MCP tools

## Try it now

**[⬇ Download Pulsar for Windows (28 MB)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.3/PulsarWorkbenchSetup-0.1.0-preview.3.exe)** · [Release notes and SHA-256](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3)

1. Download the installer, verify its SHA-256, then install. No administrator privileges required.
2. Open Pulsar from your Start menu. Click the floating Island and choose **Try / Tools → Try locally (no account)**.
3. See your real CPU, RAM, free disk space and the loaded MCP tool count. **No account, API key, Internet, AI model, screenshot or desktop control needed for this local trial.**

Want to use it with ChatGPT next? [Connect your own private MCP tunnel](docs/CHATGPT.md). You'll need a supported ChatGPT workspace and OpenAI Platform tunnel access. [New to MCP? Start here](docs/NEW_USER_FAQ.md).

> **Developer preview 0.1.0-preview.3.** The Windows installer is unsigned. Verify it before running; do not disable Windows security. The open-source app is free to download; model and hosted-service access or charges are separate.

## What does Pulsar actually do?

Pulsar is a bridge between ChatGPT and your own Windows computer. Instead of manually copying information into chat, you can ask ChatGPT to use supported local tools and return their results to your conversation.

After connecting Pulsar, try prompts like these:

| What you ask ChatGPT | What Pulsar does |
|---|---|
| "How much free RAM and disk space do I have?" | Reads actual Windows diagnostics. |
| "Check my approved project and tell me its Git branch." | Inspects the approved project without changing files. |
| "Check the computer in the background and report the results." | Runs a fixed local workflow and reports progress. |
| "Download this supported official release to my inbox." | Downloads only a verified, approved file; never runs it automatically. |
| "Help me work in this application." | Requests a limited desktop-control session with visible local approval and Stop. |

No terminal knowledge is required for these chat requests. Start with a read-only task.

## Why MCP?

```text
You → ChatGPT → Private MCP connection → Pulsar on Windows
                       ↑                       |
                       └──── Tool results ─────┘
```

ChatGPT can reason from structured local results instead of asking you to copy details or send screenshots every time. A supported background workflow can perform several predefined steps from a single request, so you don't have to wait for a separate model decision at every step.

Pulsar is not another AI model, a public remote desktop service, or a continuous live video feed. It is a request/response connection to scoped tools on your own device.

## Stay in control

- A visible, compact native Island with Stop and connection controls.
- Local approval for sensitive actions; desktop control is separately scoped to the approved app.
- Use your own private connection and locally encrypted runtime credentials.
- No remote source-update mechanism. No automatic execution of downloaded files.

## What is verified today?

**Preview 3 Windows CI passed**: 108 registered MCP tools, two reviewed background profiles, focused native Rust tests, per-user installer, and the no-account local trial before and after installation. [See the test run](https://github.com/hungle2006/pulsar-workbench/actions/runs/51562907953).

The public preview has not yet been tested end-to-end with a live ChatGPT tunnel or interactive desktop-control session. Help us learn what works on real supported setups.

## Built with Rust, Python and Go

![Pulsar architecture](docs/architecture.svg)

| Language | Role |
|---|---|
| [Rust](src/native/engine/) | Native Island, desktop controller, local safety and connection logic |
| [Python](src/bridge/) | MCP engine and scoped tools |
| [Go](src/launcher/) | Single Windows GUI launcher |

[Build from source](docs/BUILD.md) · [Native source provenance](src/native/README.md) · [PowerShell verified download helper](docs/Get-Pulsar.ps1)

## Help make Pulsar better

- [Start here: first-time FAQ](docs/NEW_USER_FAQ.md)
- [Step-by-step install](docs/QUICKSTART.md)
- [Connect to ChatGPT](docs/CHATGPT.md)
- [Ask for setup help or report an issue](https://github.com/hungle2006/pulsar-workbench/issues/new/choose)
- [Contribute](CONTRIBUTING.md)

If Pulsar saves you time, a GitHub star tells us the project is useful. Honest feedback is especially welcome from people trying MCP for the first time. Never include private credentials, tunnel IDs or unredacted screenshots in an issue.

## License and attribution

Pulsar Workbench is open source under [Apache-2.0](LICENSE). Its native Rust engine is a derivative of [DeskDive](https://github.com/lymvista/DeskDive), distributed with the original copyright and license materials in [licenses](licenses/) and [NOTICE](NOTICE). All third-party components retain their applicable licenses. Independent project; not affiliated with or endorsed by OpenAI.

Security issues: [SECURITY.md](SECURITY.md).
