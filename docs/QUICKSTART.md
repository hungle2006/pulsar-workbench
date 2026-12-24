# Quick start (English)

**Release status:** unsigned Windows x64 developer preview v0.1.0-preview.3 is available. Windows installation and local MCP smoke tests passed; actual private-tunnel and interactive desktop tests remain outstanding. The real local-trial recording is embedded on the [project home page](../README.md). Other diagrams are illustrations.

## Choose your first goal

- **Just curious?** Install and try the real local diagnostics. You do not need an AI account.
- **Want ChatGPT to work with your own PC?** Complete the local trial first, then check your eligibility in the ChatGPT connection guide before creating a private tunnel. Not every account can create a custom MCP plugin.
- **Need help from an AI assistant?** Copy this message into your usual assistant. It can guide you even before Pulsar is connected.

```text
Help me get started with Pulsar Workbench for Windows from its official
GitHub repository: hungle2006/pulsar-workbench.
Find the current official preview installer and matching SHA-256.
Explain each step in plain language. Do not run downloaded code,
change security settings, or ask me to paste any credentials into chat.
```

## 1. Install from the official release

[Download the official installer (28 MB)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.3/PulsarWorkbenchSetup-0.1.0-preview.3.exe). Check the matching [release notes and checksum](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3).

After downloading, open File Explorer → Downloads, type `powershell` into the address bar, and press Enter. Paste this command (it reads the file's checksum; it does not run it):

```powershell
(Get-FileHash .\PulsarWorkbenchSetup-0.1.0-preview.3.exe -Algorithm SHA256).Hash
```

Expected SHA-256 (case-insensitive):

```text
f085d701218c17dc3795074813af89e7b0c6944d44f0840f0ad4b9b50e5e8ff5
```

Prefer one command? Save the reviewed [Get-Pulsar.ps1](Get-Pulsar.ps1) script locally, then run:

```powershell
.\Get-Pulsar.ps1 -Version 0.1.0-preview.3 -Sha256 f085d701218c17dc3795074813af89e7b0c6944d44f0840f0ad4b9b50e5e8ff5
```

The helper downloads and verifies the exact installer without executing it. If your PowerShell policy blocks the script, use the manual download instead; do not change Windows security settings. The installer is unsigned. Open it manually only if you trust the source and checksum.

## 2. Try without an account (Preview 3)

Open Pulsar from the Start menu. Approve opening the local Island only; this does not grant desktop control. Click the Island, choose **Try / Tools**, then **Try locally (no account)**. The real result displays the registered MCP tool count, CPU threads, available RAM and free disk space on the installation drive. No runtime key, Internet access, AI model, screen capture or control is used. This local demonstration is not a live ChatGPT connection. You have completed the trial when the result shows CPU threads, memory, free disk space and the registered MCP tool count. Your hardware numbers will vary. If the panel does not open, report the version and exact error in the first-time setup issue form.

## 3. Optionally create your own connection

Open the single Pulsar control panel. In the connection section, enter only **your own** connector identifier and runtime credential, as required by your MCP provider. Keep credentials in the Windows credential store or the application's local encrypted storage, not in a repository or issue.

![Connection illustration](interface.svg)

A connection-ready indicator means the transport has connected. Check a read-only operation before requesting control. If new tools have appeared in a later manually installed release, use the AI host's normal connector refresh function.

Then follow [Connect Pulsar to ChatGPT](CHATGPT.md) for the exact custom-plugin setup steps.

## 4. Test background work

Start with a read-only request such as:
- "Check whether the local AI bridge is connected."
- "Report free disk space and memory."
- "Inspect the approved project and check syntax without running its code."

Watch the task indicator. These tasks should not take control of your mouse or keyboard.

## 5. Desktop interaction and consent

For supported desktop operations, approve the specific application/window and duration on your own machine. Keep the visible control panel accessible. If the app or window changes, stop and obtain a new approval rather than acting on stale information.

Click **Stop** to end desktop control. Use **Disconnect** to end the transport connection. Closing an unrelated app is not a substitute for disconnecting. A person at the machine must always be able to take over.

## 6. Uninstall or install a later version

Use Windows' normal installed-app removal or run a new, verified installer yourself. The public edition is designed without an MCP source-update feature. It is not designed to silently replace its executable or download and run arbitrary code.

## Support screenshots

To report a problem, capture only the Pulsar panel or a non-sensitive test window using Windows' Snipping Tool. Crop out all accounts, credentials, personal files, financial screens, private messages, and unique identifiers. Share the release version, operating system, and redacted error message alongside the screenshot.

## Reference UI images

These historical illustrations explain the controls, but may differ from Preview 3. Use the real GIF on the project home page to see the current local-trial interface.

![Internal prototype compact control panel](reference-island.png)

The label *Dừng* means **Stop**. It is the local control-stop button.

![Internal prototype connection menu](reference-connection.png)

The connection menu entries translate to **Back**, **Connect using the saved key**, **Disconnect tunnel**, **Edit tunnel ID / key**, and **Forget saved key**.
