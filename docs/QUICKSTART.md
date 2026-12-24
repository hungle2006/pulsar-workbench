# Quick start (English)

**Release status:** unsigned Windows x64 developer preview v0.1.0-preview.2 is available. Windows installation and local MCP smoke tests passed; actual private-tunnel and interactive desktop tests remain outstanding. UI illustrations are design examples, not screenshots of the shipped product.

## 1. Install from the official release

[Download the official installer (28 MB)](https://github.com/hungle2006/pulsar-workbench/releases/download/v0.1.0-preview.2/PulsarWorkbenchSetup-0.1.0-preview.2.exe). Check the matching [release notes and checksum](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.2).

After downloading, open PowerShell in the download folder:

```powershell
(Get-FileHash .\PulsarWorkbenchSetup-0.1.0-preview.2.exe -Algorithm SHA256).Hash
```

Expected SHA-256 (case-insensitive):

```text
fac6a13c9b5be70b991f42fea73bec6ac6217d8a5396333cfa6ed8762fe78c70
```

Prefer one command? Save the reviewed [Get-Pulsar.ps1](Get-Pulsar.ps1) script locally, then run:

```powershell
.\Get-Pulsar.ps1 -Version 0.1.0-preview.2 -Sha256 fac6a13c9b5be70b991f42fea73bec6ac6217d8a5396333cfa6ed8762fe78c70
```

The helper downloads and verifies the exact installer without executing it. If your PowerShell policy blocks the script, use the manual download instead; do not change Windows security settings. The installer is unsigned. Open it manually only if you trust the source and checksum.

## 2. Create your own connection

Open the single Pulsar control panel. In the connection section, enter only **your own** connector identifier and runtime credential, as required by your MCP provider. Keep credentials in the Windows credential store or the application's local encrypted storage, not in a repository or issue.

![Connection illustration](interface.svg)

A connection-ready indicator means the transport has connected. Check a read-only operation before requesting control. If new tools have appeared in a later manually installed release, use the AI host's normal connector refresh function.

Then follow [Connect Pulsar to ChatGPT](CHATGPT.md) for the exact custom-plugin setup steps.

## 3. Test background work

Start with a read-only request such as:
- "Check whether the local AI bridge is connected."
- "Report free disk space and memory."
- "Inspect the approved project and check syntax without running its code."

Watch the task indicator. These tasks should not take control of your mouse or keyboard.

## 4. Desktop interaction and consent

For supported desktop operations, approve the specific application/window and duration on your own machine. Keep the visible control panel accessible. If the app or window changes, stop and obtain a new approval rather than acting on stale information.

Click **Stop** to end desktop control. Use **Disconnect** to end the transport connection. Closing an unrelated app is not a substitute for disconnecting. A person at the machine must always be able to take over.

## 5. Uninstall or install a later version

Use Windows' normal installed-app removal or run a new, verified installer yourself. The public edition is designed without an MCP source-update feature. It is not designed to silently replace its executable or download and run arbitrary code.

## Support screenshots

To report a problem, capture only the Pulsar panel or a non-sensitive test window using Windows' Snipping Tool. Crop out all accounts, credentials, personal files, financial screens, private messages, and unique identifiers. Share the release version, operating system, and redacted error message alongside the screenshot.

## Reference UI images

The following are saved UI render previews from the earlier internal prototype. They show the control concept, with no real credentials or personal desktop content, and are **not** photographs of an installed public version. The public preview uses the Pulsar branding; these reference images are retained only to explain the earlier interface.

![Internal prototype compact control panel](reference-island.png)

The label *Dừng* means **Stop**. It is the local control-stop button.

![Internal prototype connection menu](reference-connection.png)

The connection menu entries translate to **Back**, **Connect using the saved key**, **Disconnect tunnel**, **Edit tunnel ID / key**, and **Forget saved key**.
