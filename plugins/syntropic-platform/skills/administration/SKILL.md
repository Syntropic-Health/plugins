---
name: administration
description: Use for Syntropic Platform Atlas content, changelog entries, and shared staff role administration.
---

# Syntropic Platform administration

Use the `syntropic-platform` connection for platform requests. Check that it exposes a platform-only tool such as `list_roles` or `list_changelog_entries` before using Atlas. Atlas tools also exist for individual organizations. If only staff tools are available, stop and ask the user to reconnect with organization `platform` and check that the consent page says **Syntropic Platform**.

## Atlas

Find the group and topic, then read the target article before editing. Resolve ambiguous matches by title and location. Preserve existing attachments and unrelated content. Check the contents of a group or topic before deleting it and confirm the scope of any cascading deletion.

## Changelog

Use `list_changelog_entries` to check for existing entries, available categories and the audience. Keep drafts unpublished. Only publish or schedule when the user requests it and the audience and timing are clear. Preserve the audience when editing text. Verify the saved state and report whether the entry is a draft, scheduled or published.

## Shared roles

Use `list_roles` and `list_role_permission_keys` to identify the role, affected account count and exact permission keys. Shared role changes affect every organization using the role. For tools with a dry run, show the preview first. Apply that exact change only after confirmation, then verify the result.
