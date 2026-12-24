# New to Pulsar Workbench?

You do not need to be a software developer.

**What is it?** Pulsar is a small Windows app that brings a set of local tools to an AI assistant through MCP. You remain in control: start, stop, and approve sensitive actions locally.

**Why connect it to ChatGPT?** Instead of asking you to manually copy every detail, a supported ChatGPT connector can request local diagnostics, inspect an approved project, run a bounded background check, or request a locally approved desktop action. Pulsar returns tool results to the chat. It is not an AI model and does not provide unrestricted or continuously streaming control.

**What is MCP in plain English?** Think of it as a connector between the AI you already use and tools installed on your computer. ChatGPT sends a request; Pulsar runs an eligible local tool; the result comes back to the conversation. A connector does not turn the AI into your Windows administrator.

**How do I start?** Download the current installer from [Releases](https://github.com/hungle2006/pulsar-workbench/releases), verify the matching SHA-256, and open it yourself. See the [step-by-step installation guide](QUICKSTART.md). The preview installer is unsigned; do not disable Windows security.

**Do I need ChatGPT to open Pulsar?** No. You can install and open the app without an account or credential. From the Island choose **Try / Tools → Try locally (no account)** to view actual local CPU, RAM, free disk and MCP tool count. It needs no Internet, API key or AI model. A functioning private ChatGPT integration is a separate step. The latest tested features and limitations are listed on the release page.

**What should happen on my first run?** The local trial should show real CPU threads, available and total memory, free disk space on the installation drive, and the registered MCP tool count. Preview 3's Windows test returned 108 tools. Your memory and disk values will differ. If it reports an error, you do not need to create a tunnel to troubleshoot the local trial.

**Can I test the actual ChatGPT connection next?** Yes, if your account and workspace support private MCP tunnels. OpenAI currently documents full custom MCP access for eligible Business and Enterprise/Edu web workspaces. Check whether Plugins → + → Add custom MCP server → Tunnel is available before creating any keys. If it is not available, the local trial still works. After setup, ask ChatGPT to report Windows version and available memory using read-only background tools. The local trial is already CI-verified; a real ChatGPT connection still needs independent user testing.

**Do I have to pay?** The Pulsar source and preview installer are provided without a purchase charge. Connecting a model or hosted service may have separate access requirements and billing. Do not assume API usage is included in ChatGPT subscriptions.

**Can Pulsar see my entire computer?** Connecting the transport does not grant unrestricted control. Desktop actions and sensitive operations are subject to local permission and scope. Click Stop to end control or Disconnect to end the transport.

**Where do my keys go?** Only into your own local connection settings. Never post credentials in chat, screenshots, or issues. See [ChatGPT connection instructions](CHATGPT.md).

**What if Windows warns me about an unknown publisher?** The preview is unsigned. Verify the release checksum. If you do not trust it or Windows policy disallows unsigned apps, stop and wait for a signed release. Do not turn off protections.

**Can someone help?** Open [first-time setup help](https://github.com/hungle2006/pulsar-workbench/issues/new/choose). Describe the step where you got stuck. You do not need to share any private data.
