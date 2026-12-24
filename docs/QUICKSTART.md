# Quick start (English)

**Release status:** the public Windows installer is not yet available. This is an illustrated setup guide for the intended distribution; UI illustrations are design examples, not screenshots of a shipped product.

## 1. Install from the official release

Open the project's [Releases](https://github.com/hungle2006/pulsar-workbench/releases) page and select an explicitly versioned Windows installer after a verified release is available. Compare its SHA-256 with the published checksum:

```powershell
Get-FileHash .\PulsarWorkbenchSetup.exe -Algorithm SHA256
```

The file name is illustrative; use the exact filename from the release. Do not disable Windows security or run an unverified download. For a command-line download, first save `Get-Pulsar.ps1` from this repository, then use its `-Version` and `-Sha256` parameters with the actual release values.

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

The following are saved UI render previews from the earlier internal prototype. They show the control concept, with no real credentials or personal desktop content, and are **not** photographs of an installed public version. The public build will use the Pulsar name and English labels.

![Internal prototype compact control panel](reference-island.png)

The label *Dừng* means **Stop**. It is the local control-stop button.

![Internal prototype connection menu](reference-connection.png)

The connection menu entries translate to **Back**, **Connect using the saved key**, **Disconnect tunnel**, **Edit tunnel ID / key**, and **Forget saved key**.
