# Syntropic plugins

<img src="plugins/syntropic/assets/logo.jpg" alt="Syntropic logo" width="160">

The Syntropic plugin marketplace for Codex. Connect to your Syntropic organization to work with team messages, knowledge, tasks, and practice workflows.

## Install

Add this marketplace with the Codex CLI:

```sh
codex plugin marketplace add Syntropic-Health/plugins
codex plugin add syntropic@syntropic
```

In the Codex app, refresh the Plugins page to see the installed Syntropic plugin. Start a new task so Codex loads the plugin's tools.

## Connect your organization

Use the plugin's connection prompt to sign in to Syntropic. When prompted, enter your organization's tenant name, sign in, and approve access.

Every organization uses the same MCP endpoint:

```text
https://platform.syntropic.com/mcp
```

The organization is selected during authorization. You do not need a separate package or endpoint configuration for each tenant. Each user signs in with their own account. Installing the plugin does not grant membership in a Syntropic organization or change that user's permissions.

## Example requests

- Find messages in a Syntropic channel.
- Search the Syntropic knowledge base.
- Show my pending Syntropic tasks.

Available tools and data depend on the connected user's permissions.

## Workspace installation

A workspace admin can import this repository through **Admin > Plugins > Add > Import marketplace**. Use `https://github.com/Syntropic-Health/plugins` as the source and leave the path empty. Set access for the intended workspace roles after import.

This package declares a remote MCP server in `.mcp.json`. Workspace imports of this form are currently marked **Desktop only**. See [OpenAI's workspace plugin documentation](https://learn.chatgpt.com/docs/enterprise/plugin-management) for supported clients and app connection requirements.

## Package contents

```text
.agents/plugins/marketplace.json
plugins/syntropic/
  .codex-plugin/plugin.json
  .mcp.json
  assets/logo.jpg
```

The marketplace is named `syntropic`, and the plugin is named `syntropic`. The package contains connection metadata and the Syntropic icon. Authentication is handled by the MCP client's sign-in flow; credentials are not part of the package.

For the package and marketplace formats, see [OpenAI's plugin packaging documentation](https://developers.openai.com/plugins/build/plugins).
