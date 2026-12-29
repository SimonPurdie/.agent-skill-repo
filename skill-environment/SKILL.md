---
name: skill-environment
description: The user's skill repo locations, installation and sync. Use before adding, changing or removing any skill.
---

# Skill environment

The user keeps user-level (global) skills in an authoritative repo at `C:\Users\Simon\.agent-skill-repo`.

Windows and WSL `~/.agents/skills` trees are generated. The user's Clankerskills app replaces both entire trees using agent-skill-repo as the source of truth, so make every change in the repo and then sync. `~/.claude/skills` links to the generated Windows tree.

The repo `.skill-selector.json` tracks currently active skills and maps their sources to destinations - allowing skills in the repo to be organised in "packs" while maintaining a flat folder structure in the destination folders.

## Syncing

After changing skills in the repo, apply the change to Windows and WSL yourself:

```
node "F:\hbox apps\clankerskills\dist\server\cli.js" sync
```

From WSL, run the same command with `/mnt/e/nodejs/node.exe`. It works whether or not the app is open.

- `status` previews a sync without changing anything. Run it first: a sync applies every pending repo change, not only yours.
- A new skill stays inactive until you add `--activate NAME`. Activate the ones the user asked you to add; leave other inactive skills as they are. A pack is activated as a whole.
- After removing or renaming an active skill, add `--deactivate OLD-NAME`.
- If sync refuses because an active copy has edits missing from the repo, compare them and carry the edits into the repo. Use `--discard-edits` once everything worth keeping is there; ask the user when you can't tell.

The work is done when `status` reports `Up to date.`

## Placement

Skills intended to be system-wide should not reside in locations other than listed above, such as harness specific folders (`.codex` `.claude`) unless they are genuinely intended for harness specific use only.

These requirements apply only to user-level (global) skills. Other skills, including project-local skills, are exempt.