# Connect Pulsar Workbench to ChatGPT

The Windows application and ChatGPT plugin are two parts of the same workflow: the application stays on your own device; ChatGPT connects through your own authorized private MCP tunnel.

> [The Windows developer preview is available](https://github.com/hungle2006/pulsar-workbench/releases/tag/v0.1.0-preview.3). Installation, the no-account local trial and local MCP smoke tests passed, but the public preview has not yet been exercised with a real ChatGPT account or interactive desktop session. The visual guides are illustrations, not screenshots of a public installation.

## Prerequisites

- A supported Windows computer and the verified Pulsar Workbench installer.
- An eligible ChatGPT web workspace with permission to create custom MCP plugins. OpenAI currently documents full custom MCP access for Business and Enterprise/Edu, with role and workspace restrictions. Do not assume a personal subscription or a Platform account grants this permission.
- Access to an OpenAI Platform organization that supports Secure MCP Tunnel. Workspace permissions and availability differ by account.

### 0 · Check eligibility before creating any keys

On ChatGPT web, choose the intended workspace, then open **Plugins → + → Add custom MCP server**. Under **Connection**, look for **Tunnel**. If the option is unavailable, check with your workspace admin. Business creation is limited to owners/admins; Enterprise/Edu may also authorize selected members. See [OpenAI's current eligibility and permissions guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt).

If you cannot access this setup, stop here. Pulsar's no-account local trial still works; there is no need to create a tunnel or pay for a model just to try it. A Platform tunnel alone does not establish ChatGPT workspace eligibility.

### 1 · Create a private tunnel

Open [OpenAI Platform tunnel settings](https://platform.openai.com/settings/organization/tunnels).

1. Select your own Platform organization.
2. Create a tunnel for this device. Associate it with the ChatGPT workspace where you intend to use Pulsar.
3. Copy your tunnel identifier. Create a restricted runtime API key for the tunnel client using the Platform's permissions controls.
4. Ensure the tunnel creator has **Tunnels Read + Manage** and the runtime/operator has **Tunnels Read + Use**. Keep the key private.

Do not paste the runtime key into ChatGPT or a GitHub issue. Do not reuse the maintainer's credentials. See the [official Secure MCP Tunnel guide](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels) for current permissions, associations and setup.

### 2 · Connect on Windows

Open the installed Pulsar Workbench shortcut. Expand its control panel, select **Connection**, and enter your own tunnel ID and runtime key through the local credential dialog. Save it only on your own computer if desired.

![Connection panel illustration](interface.svg)

Select Connect. Wait for the local readiness indicator. Connecting the transport does not grant desktop control; that has its own local approval.

### 3 · Register the custom plugin inside ChatGPT

Go to [ChatGPT Plugins](https://chatgpt.com/plugins). Find the add button rather than searching for Pulsar in the public marketplace.

| Field | Suggested value |
| --- | --- |
| Name | Pulsar Workbench |
| Description | Local Windows AI workbench for scoped background tasks and owner-approved desktop interaction |
| Connection | Tunnel |
| Tunnel | Your own authorized tunnel ID |
| Authentication | No separate MCP authentication only for the private tunnel configuration that is already protected by your account/workspace access; otherwise use the authentication required by your server |

Do not select OAuth if the installed private server does not implement OAuth. Do not use an unauthenticated public URL. Read the risk notice, review the connection, and create the custom plugin. Install or enable it in your personal/workspace plugin list.

![Illustration of the ChatGPT custom plugin setup](chatgpt-setup.svg)

This follows OpenAI's [plugin connection and testing guide](https://developers.openai.com/plugins/deploy/connect-chatgpt). A private Secure MCP Tunnel is for the owner's private connection, not a public ChatGPT marketplace publication.

### 4 · Use Pulsar in chat

Start a new conversation. Type `@` and choose **Pulsar Workbench**, then try a safe first prompt:

> Check the current MCP connection and report the computer's Windows version and available memory. Use background tools only; do not interact with the desktop.

After completing the check, try an approved project:

> Inspect my locally approved Git project. Report its current branch and syntax-check results without running project code or changing files.

Other beginner-friendly prompts after connecting:

- "Run the supported computer-health check in the background and summarize the result."
- "Check my approved project and report the current Git branch. Don't modify anything."
- "If this official download is supported, show me its verification details before saving it to my Pulsar inbox."

MCP carries structured tool requests and results between the chat and your own computer. The assistant can continue reasoning from results rather than asking you to copy every detail. A supported local background workflow can run several pre-defined steps from one request. ChatGPT itself remains the reasoning assistant, and the private tunnel must be active. Pulsar does not make ChatGPT subscriptions include external model API usage, nor does it give unlimited Windows access.

For desktop tasks, tell ChatGPT which app you intend to use and approve the specific scope in the local control panel. Never approve a request you did not initiate. Use Stop whenever you want to take back control.

### 5 · Verify and troubleshoot

- **Tunnel not listed:** confirm the Platform organization and ChatGPT workspace association; check your tunnel permissions.
- **Connector creation fails:** ensure the local app and Tunnel are still running; check readiness, wait if the service reports a rate limit, and retry only when the connection is healthy.
- **Tools are missing after a manually installed release:** reconnect the local Tunnel, then open the custom plugin connection, choose **Refresh**, and start a new chat.
- **Desktop action refused:** check the local app/window and the requested permission. Do not disable approval or safety controls.
- **End access:** stop desktop control, disconnect the Tunnel, and disable the custom plugin if desired. A runtime key may be revoked in Platform separately.

Do not share private tunnel ZIPs, keys, or screenshots containing identifiers with other people. A user should create a new private connection for each machine they own.
