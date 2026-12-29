---
name: spring-clean
description: Hunt down clutter across the computer, sort dead from ongoing, and clear what you approve. Or name something new it should look for.
argument-hint: "Nothing for a full clean, a drive or cranny to focus on, or a new kind of clutter to learn"
disable-model-invocation: true
---

# Spring clean

Clutter piles up in more places than the user can remember. This skill does the remembering; how to hunt and clear is your call.

- `crannies/` has one file per kind of clutter, holding what you'd otherwise miss about it. It's a starting point: look for clutter it doesn't cover too.
- `decisions.md` holds what the user has chosen to keep, and why. It may not exist yet.

Read and edit both in the source copy, `C:\Users\Simon\.agent-skill-repo\spring-clean` (`/mnt/c/Users/Simon/.agent-skill-repo/spring-clean` from WSL). The installed copy is generated, so it can lag and edits to it are lost.

## Cleaning

Cover both Windows and WSL unless asked for less. Clear only what the user has approved.

The user has lost track of most of this, so sizes and paths won't be enough to decide on. Tell them what each thing is, whether it looks **dead** or **ongoing**, and what would be lost with it. Let them approve the clearly dead in one go, and spend their attention on the uncertain ones.

Record what they choose to keep in `decisions.md`, with enough evidence to notice if the situation changes. Raise it again only when it has.

## Learning

When the user mentions something to look for, or a clean teaches you something, update the crannies. Look at a real example first. Write down only what a capable agent wouldn't know or would get wrong: surprising locations, lookalikes worth keeping, traps in clearing it.

The repo is public. Crannies describe kinds of things; personal paths, project names and choices belong in `decisions.md`, which Git ignores.
