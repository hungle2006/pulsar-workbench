# New to Pulsar Workbench?

You do not need to be a software developer.

**What is it?** Pulsar is a small Windows app that brings a set of local tools to an AI assistant through MCP. You remain in control: start, stop, and approve sensitive actions locally.

**Why connect it to ChatGPT?** Instead of asking you to manually copy every detail, a supported ChatGPT connector can request local diagnostics, inspect an approved project, run a bounded background check, or request a locally approved desktop action. Pulsar returns tool results to the chat. It is not an AI model and does not provide unrestricted or continuously streaming control.

**How do I start?** Download the current installer from [Releases](https://github.com/hungle2006/pulsar-workbench/releases), verify the matching SHA-256, and open it yourself. See the [step-by-step installation guide](QUICKSTART.md). The preview installer is unsigned; do not disable Windows security.

**Do I need ChatGPT to open Pulsar?** No. You can install and open the app without an account or credential. From the Island choose **Try / Tools → Try locally (no account)** to view actual local CPU, RAM, free disk and MCP tool count. It needs no Internet, API key or AI model. A functioning private ChatGPT integration is a separate step. The latest tested features and limitations are listed on the release page.

**Do I have to pay?** The Pulsar source and preview installer are provided without a purchase charge. Connecting a model or hosted service may have separate access requirements and billing. Do not assume API usage is included in ChatGPT subscriptions.

**Can Pulsar see my entire computer?** Connecting the transport does not grant unrestricted control. Desktop actions and sensitive operations are subject to local permission and scope. Click Stop to end control or Disconnect to end the transport.

**Where do my keys go?** Only into your own local connection settings. Never post credentials in chat, screenshots, or issues. See [ChatGPT connection instructions](CHATGPT.md).

**Can someone help?** Open [first-time setup help](https://github.com/hungle2006/pulsar-workbench/issues/new/choose). Describe the step where you got stuck. You do not need to share any private data.
