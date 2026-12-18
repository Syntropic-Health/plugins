# Syntropic plugins

Choose the plugin for the account you use. Both work with Codex, Claude Desktop, and Claude Code.

| Plugin | Who uses it | Example request | Claude Desktop |
| --- | --- | --- | --- |
| <img src="plugins/syntropic/assets/logo.jpg" alt="" width="48"> **Syntropic** | Organization staff | Show my pending tasks. | [Download ZIP](https://github.com/Syntropic-Health/plugins/raw/refs/heads/main/downloads/syntropic.zip) |
| <img src="plugins/syntropic-platform/assets/logo.webp" alt="" width="48"> **Syntropic Platform** | Platform administrators | List scheduled changelog entries. | [Download ZIP](https://github.com/Syntropic-Health/plugins/raw/refs/heads/main/downloads/syntropic-platform.zip) |

## Sign in

- **Syntropic** connects to your organization's messages, knowledge, tasks, and practice workflows. Enter your organization's tenant name and check the organization on the consent page.
- **Syntropic Platform** manages Platform Atlas content, changelog entries, and shared staff roles. Enter `platform` at **Choose your organization** and sign in with your platform account. Confirm that the consent page says **Syntropic Platform**.

Both plugins use `https://platform.syntropic.com/mcp`. Syntropic determines access from the authenticated account and its permissions. Installing a plugin grants no additional privileges. If your client reuses a connection for this URL, check the account before proceeding. Use separate client profiles if you need to keep two accounts signed in and the client combines them.

## Codex

Add the marketplace once.

```sh
codex plugin marketplace add Syntropic-Health/plugins
```

If you already have the GitHub marketplace, refresh it with `codex plugin marketplace upgrade syntropic`. Run the install command for each account you use.

```sh
codex plugin add syntropic@syntropic
codex plugin add syntropic-platform@syntropic
```

Refresh the Plugins page and start a new task. Use `codex mcp list` to check the server names. If prompted, complete sign-in for the selected connection. You can also run `codex mcp login syntropic` or `codex mcp login syntropic-platform`.

## Claude Desktop

1. Download the ZIP for your account from the table above. Keep it zipped.
2. Open [Customize](https://claude.ai/customize) and choose **Plugins**. Use **Add** and **Upload plugin** to select that ZIP. If the sidebar shows **Plugins**, start there.
3. Connect the included MCP server and complete the sign-in steps above. In a managed workspace, an owner may need to enable the connector first.

For a connection without the bundled skill, add a custom web connector in **Connectors** with the same MCP URL and OAuth. See [Claude plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) and [Claude connectors](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities).

## Claude Code

To install directly from GitHub, add the marketplace once, then run the install command for the plugin you need. Skip this if the plugin already synced from your Claude account.

```sh
claude plugin marketplace add Syntropic-Health/plugins
claude plugin install syntropic@syntropic
claude plugin install syntropic-platform@syntropic
```

Open `/mcp` to check the connection and sign in.

## Check the account before editing

Start with the read-only example for your account. A Platform connection should offer `list_roles` and `list_changelog_entries`. A staff connection should only offer the tools granted to that staff account. Both accounts can have Atlas tools. If the tools or organization are unexpected, reconnect before making changes. Shared role changes can affect multiple organizations.

## Workspace installation

A ChatGPT workspace admin can import this repository through **Admin → Plugins → Add → Import marketplace**. Use `https://github.com/Syntropic-Health/plugins` as the source and leave the path empty. Set access for the intended workspace roles. See [workspace plugin management](https://learn.chatgpt.com/docs/enterprise/plugin-management) for supported clients and app connection requirements.

## Maintaining the plugins

The Codex catalog is in `.agents/plugins/marketplace.json`. The Claude catalog is in `.claude-plugin/marketplace.json`. Both reference the same plugin directories under `plugins/`. Keep the portable, Codex and Claude manifests in sync when changing a plugin's version, connection or branding.

Run `python3 scripts/package_claude.py` to rebuild the two Desktop archives, then `python3 scripts/package_claude.py --check` to check for stale files. Commit the updated ZIPs with the source. See [Codex plugin packaging](https://developers.openai.com/plugins/build/plugins) and the [Claude plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference).
