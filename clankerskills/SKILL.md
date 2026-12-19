---
name: clankerskills
description: Manage personal skill sources, pack selection and sync across Windows and WSL. Use before creating, installing, editing, enabling, disabling or removing a personal skill, including through an installer.
---

# Clankerskills

Keep explicitly project-local skills in their project. For personal skills, use the Windows repository at `C:\Users\Simon\.agent-skill-repo` (`/mnt/c/Users/Simon/.agent-skill-repo` in WSL). Override any installer default such as `.codex/skills`. Stage downloads outside the active trees.

## Check before changing anything

Both Windows and default WSL `~/.agents/skills` trees are generated. Sync replaces **both entire trees**. Read the repository's `.skill-selector.json` to map each active `destinationName` to its `sourceRelativePath` via `resolvedSkills`. Compare names and file contents on both targets with the sources before editing so you can distinguish pre-existing differences from your changes.

If sync would erase unregistered files or unrelated edits, identify the affected paths and stop before syncing. Independent source work can still proceed. Leave selector and journal writes to the app.

## Change the source or selection

- Create a standalone skill at `<name>/SKILL.md`. For an install, enable it too unless the user wants source only.
- Edit the existing source in place. Re-sync active changes and preserve disabled status for inactive skills.
- A pack has no root `SKILL.md`. Its immediate `<pack>/<name>/SKILL.md` children activate together and flatten by folder name. Check for destination collisions and flag changes affecting siblings before proceeding.
- Enable or disable by selecting or deselecting the entry. Keep the source on disable. For permanent removal, deactivate and verify before deleting the requested source.

## Apply and verify

Use the Windows app through HBOX at http://127.0.0.1:43127. For setup see `E:\_projects\clankerskills\README.md` (`/mnt/e/_projects/clankerskills/README.md` in WSL).

For automation, follow the app client from Windows. Fetch `GET /api/state`, inspect warnings, recovery status and both targets, and reconcile the saved selection with current catalog IDs. Send `POST /api/sync` with JSON `selectedEntryIds` containing the **full** intended selection, preserving unrelated entries. Supply the matching Origin, JSON content type and `x-clankerskills-csrf` from the state's `csrfToken`.

Verify the saved selection and the resulting files on both targets against the intended sources. If blocked, report what was saved and what remains unapplied. Never substitute manual copies for sync.
