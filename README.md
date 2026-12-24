# Pulsar Workbench

**Ask ChatGPT to work with your Windows PC, not just talk about it.**

An open-source desktop companion that connects your own computer to ChatGPT through MCP. Check system health, inspect approved projects and run bounded background workflows from a chat. You decide when desktop control is allowed.

[**Download for Windows · 28 MB**](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.3/PulsarWorkbenchSetup-0.1.0-preview.3.exe) | [Connect to ChatGPT](docs/CHATGPT.md) | [New to MCP?](docs/NEW_USER_FAQ.md)

![Windows preview build](https://github.com/hungle2006/pulsar-workbench/actions/workflows/windows-preview.yml/badge.svg) · Apache-2.0 · Windows x64 · 108 MCP tools

![Pulsar Workbench Preview 3 real no-account local trial](docs/demo-preview-3.gif)

*Actual 24-second Windows CI recording: the native Island and its no-account diagnostic result. CI invokes the same fixed read-only trial directly because synthetic menu clicks are intentionally blocked. This is not a live ChatGPT control demo.*

## Try it in three steps

> **Developer preview 0.1.0-preview.3.** The installer is unsigned. Verify its checksum before running; do not disable Windows security.

1. Download the installer above. [Check the release notes and SHA-256](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3).
2. Install and open **Pulsar Workbench** from the Start menu. No administrator privileges required.
3. Click the floating Island → **Try / Tools → Try locally (no account)**.

**You should see:** your CPU threads, available RAM, free disk space and registered MCP tools (108 in the Preview 3 CI test). Your hardware values will differ.

No account, API key, Internet connection, model or desktop-control permission is needed for the local trial. Need step-by-step installation or help from another assistant? See the [beginner quick start](docs/QUICKSTART.md).

## Make your first ChatGPT request

Full custom MCP access is currently documented for eligible ChatGPT Business and Enterprise/Edu web workspaces, subject to permissions. Check **Plugins → + → Add custom MCP server → Tunnel** first. If unavailable, you can still try local diagnostics with no account.

Once you have connected your private tunnel, select Pulsar Workbench and paste:

```text
Check my Windows version, available RAM and free disk space.
Use read-only background tools. Do not click, type or change files.
```

ChatGPT should return actual values from your computer, rather than instructions for finding them yourself. If the connection is not ready, troubleshoot it before trying desktop control.

| What else can I ask? | What Pulsar is designed to do |
| --- | --- |
| "What is the Git branch of my approved project?" | Inspect the project without modifying files. |
| "Run a computer-health check while I keep working." | Run a supported local workflow and report results. |
| "Show verification details for this supported official download." | Save only an approved, verified file to the inbox; never run it automatically. |
| "Help me interact with this app." | Request a scoped desktop session with local approval and a visible Stop control. |

These are example connected workflows, not claims of live end-to-end testing in the public preview.

## Why use MCP?

Think of MCP as the bridge between chat and the tools on your PC:

```text
Your request → ChatGPT → private MCP connection → Pulsar on Windows
                  ↑                                      |
                  └──────── structured results ─────────┘
```

Instead of repeatedly copying system information into chat, the assistant can reason from returned local results. Supported background workflows can run several predefined steps locally without a separate model decision between every step.

| Mode | Local trial | Connected to ChatGPT |
| --- | --- | --- |
| What you get | Real system diagnostics and tool count | Eligible local tools from chat |
| Account required? | No | Supported ChatGPT workspace + your private tunnel |
| Desktop control? | No | Only with separate scoped local approval |

Pulsar is not an AI model, a public remote desktop service or a continuous video feed. The open-source app is free to download; model and hosted-service access or charges are separate.

## Stay in control

- A compact native Island with visible Stop and connection controls.
- Local approval for sensitive actions; desktop control is scoped to the approved app.
- Your own private connection and locally encrypted runtime credentials.
- No remote source-update mechanism or automatic execution of downloaded files.

## Built with Rust, Python and Go

![Pulsar architecture](docs/architecture.svg)

| Language | Role |
| --- | --- |
| Rust | Native Island, desktop controller and local safety |
| Python | MCP engine and scoped background tools |
| Go | Single Windows GUI launcher |

[Build from source and review architecture](docs/BUILD.md).

## What is verified today?

**Preview 3 Windows CI passed:** 108 MCP tools, two reviewed background profiles, focused native Rust tests, per-user installer and the local trial before and after installation. [See the test run](https://github.com/hungle2006/pulsar-workbench/actions/runs/51562907953).

The public preview still needs real-world testing with a private ChatGPT tunnel and interactive desktop control. A green CI check is not a full security audit.

## Try it, tell us what happened

First time using MCP? Your feedback matters even if you are not a developer. [Share a first-run result, get setup help, or report a bug](https://github.com/hungle2006/pulsar-workbench/issues/new/choose). Tell us the preview version, which step worked or failed, and what you expected. Never include private credentials, tunnel IDs or unredacted screenshots.

If this project is useful, star it so others can find it. Contributions to installation, accessibility, documentation and reproducible tests are welcome.

## License and attribution

Pulsar Workbench is open source under Apache-2.0. Its native Rust engine is derived from DeskDive, with original copyright and third-party licenses preserved in the [NOTICE](NOTICE) and repository license files. All third-party components retain their applicable licenses. Independent project; not affiliated with or endorsed by OpenAI.

Security issues: [SECURITY.md](SECURITY.md).
