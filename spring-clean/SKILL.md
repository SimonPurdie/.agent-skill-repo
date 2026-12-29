---
name: spring-clean
description: Find clutter on the user's computer, report what can be removed, and remove what the user approves.
disable-model-invocation: true
---

# Spring clean

Clutter builds up in more places than the user can keep track of. Find it across Windows and WSL, report it so the user can decide quickly, then remove what the user approves.

## Saved knowledge

Knowledge from earlier cleans is in `.config/spring-clean/` in the **Windows** user folder. Agents in WSL use that same folder, not the one in the WSL home. Create anything missing.

- `crannies/` has one file per kind of clutter, recording what a capable agent wouldn't know or would get wrong: surprising locations, lookalikes worth keeping, traps in removing it. Clutter with no file yet is still in scope.
- `decisions.md` records what the user decided and **why**. Apply the reasoning to similar cases, not only to the item it was written about.

Update both as the work teaches something new or the user points something out. Check a real example before adding to a cranny.

## Report

Deliver this report before removing anything.

1. **Summary**: free space on each drive, and how much could be recovered.
2. **Safe to remove**: items the evidence shows are finished with, where nothing unique would be lost. The user can approve this section as a whole. For each: location, size, what it is, and why it is safe.
3. **Needs a decision**: items that may still matter or may hold the only copy of something. For each: location, size, what it is, when it was last used, what would be lost, and a recommendation. Investigate until the description would remind the user what the item was for.
4. **Left alone**: a brief account of what is still in use or settled by an earlier decision.
5. **Not checked**: anywhere skipped or unreadable, and why.

Find a way to present the report in a way that's easy for the user to browse, interact with, and reply to. Don't just send them a big chat message.

After removing the approved items, report the space actually recovered, anything that failed, and what was added to the saved knowledge.
