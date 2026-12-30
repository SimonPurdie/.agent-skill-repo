---
name: skill-environment
description: The user's skill repo locations, installation and sync. Use before adding, changing or removing any skill.
---

# Skill environment

The user manages user-level (global) skills with their Clankerskills app. Its library is a list of links: some skills come from GitHub, others are read in place from folders on this PC.

Windows and WSL `~/.agents/skills` trees are generated. Every sync replaces both entire trees and overwrites edits made there, so change a skill at its source and then sync. `~/.claude/skills` links to the generated Windows tree.

`list` shows where each skill comes from:

- **A folder path**: edit the skill there. Skills the user looks after are in `C:\Users\Simon\.agent-skill-repo`; some live in the project they belong to.
- **A GitHub path**: the skill belongs to someone else and has no editable copy here. Ask the user before replacing one with a local version.

## Commands

```
node "F:\hbox apps\clankerskills\dist\server\cli.js" list
```

From WSL, run the same command with `/mnt/e/nodejs/node.exe`. It works whether or not the app is open.

- `status` shows what a sync would change. Run it first: a sync applies every pending change, not only yours.
- `sync` copies what is on to Windows and WSL.
- `add LINK|FOLDER` adds a skill, or a pack when the link holds several. New skills start on. Put a new skill in `.agent-skill-repo` unless it belongs to a project, then add its folder.
- `on NAME`, `off NAME` and `remove NAME` change the list. Leave skills the user did not mention as they are.
- `update [NAME]` moves GitHub skills to their newest version. Run it only when the user asks for updates.

The work is done when `status` reports `Up to date.`

## Placement

Skills intended to be system-wide should not reside in locations other than listed above, such as harness specific folders (`.codex` `.claude`) unless they are genuinely intended for harness specific use only.

These requirements apply only to user-level (global) skills. Other skills, including project-local skills, are exempt.
