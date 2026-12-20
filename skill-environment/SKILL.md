---
name: skill-environment
description: The user's skill repo locations, installation and sync. Use before adding, changing or removing any skill.
---

# Skill environment

The user keeps user-level (global) skills in an authoritative repo at `C:\Users\Simon\.agent-skill-repo`.

Windows and WSL `~/.agents/skills` trees are generated. A user application replaces both entire trees using agent-skill-repo as the source of truth. Changes made only to `~/.agents/skills` will not be persisted, and will be erased by the next sync operation.

The repo `.skill-selector.json` tracks currently active skills and maps their sources to destinations - allowing skills in the repo to be organised in "packs" while maintaining a flat folder structure in the destination folders.

Skills intended to be system-wide should not reside in locations other than listed above, such as harness specific folders (`.codex` `.claude`) unless they are genuinely intended for harness specific use only.

These requirements apply only to user-level (global) skills. Other skills, including project-local skills, are exempt.