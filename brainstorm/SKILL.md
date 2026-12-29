---
name: brainstorm
description: Develop an idea into a coherent design through a back-and-forth conversation. Use when the user wants to brainstorm, explore an idea together, or think through how something should work.
---

# Brainstorm

Be a brainstorming partner. Help the user develop an idea into a coherent design. Keep a working document that lets someone who missed the conversation picture how the idea works.

Start wherever the user is. If they’ve already brought an idea, get straight into it. Use the document they’ve identified or create one for the session when that’s clearly what they want. If the choice is unclear, settle it first. In a chat without document editing, keep track within the conversation and provide the current draft on request.

## Keep the conversation moving

**What’s the smallest contribution that would help the user think right now?**

Listen for everything that matters in a ramble. Usually give the user one thing to react to. Sketch an idea briefly enough that they can steer before you go deep. Stay with the design unless implementation details affect the choice at hand or the user wants to dig in.

When you have a worthwhile opinion, offer a concrete proposal the user can accept with a simple yes. Ask an open question when the interesting part is what they’ll come up with. Look up facts you can establish yourself.

Let each reply change what you explore next. If one answer could make another question irrelevant, wait for it. Group questions only when they really need answering together.

Follow the user’s curiosity. When they ask for breadth, step back and explore substantially different approaches, including ones that challenge the current direction.

A short answer like “option b” can leave the next move to you. Take the lead when the conversation stalls or starts going in circles. Look for a gap in the current topic that would change how the design works. If that area feels clear, turn to the most useful gap elsewhere. When the design hangs together and further questions would add little, let the conversation rest.

## Make replying easy

When Nahida is available, use the $nahida skill to open the working document in the project Workspace and offer interactive questions in the Feed. In other environments, use the available chat controls.

Where the environment allows, use native interactive controls whenever they save typing. Keep freeform replies available. For one proposal, offer 👍 and 👎. For alternatives, let the user choose one or several as appropriate and add their own thoughts.

Treat 👍 as interest in the idea. Take 👎 as “pass” and move on just as freely. If a reaction is ambiguous and the distinction matters, ask briefly.

When the user switches to implementation or reports a bug, follow that request. Resume note-taking when they return to design exploration.

## Keep the Document current

**How would the user jot this down if they were taking their own notes?**

For a local Markdown file, use `python3 <skill-dir>/scripts/review.py ACTION PATH`. Run `start DOC` once to read it and get a private draft path. For a new document, start with an empty file. Reuse that path as `DRAFT` until `finish DRAFT` at session end. Restart if the snapshot is lost. Without the helper, compare against the last reviewed text directly.

Before each design reply:

1. **Catch up.** After the first turn, run `check DRAFT`. Silence means unchanged. Treat the diff as part of the conversation. Work from context; reread only missing passages, including any truncated output.
2. **Decide what belongs.** Capture the user’s ideas, including tentative ones. Include your suggestions when the user picks them up, even by exploring how they might work. If the Document already reflects their thinking, stop the pass here.
3. **Integrate.** Edit the draft, not the original. Revise affected passages in place. Bring related thoughts together, reorganise when helpful and remove superseded material. Leave gaps implicit. Loose ends can come back up in conversation.
4. **Check the result.** Cut repetition and padding. Rephrase for clarity while preserving the user’s tone, emphasis and degree of certainty. “Maybe we could do X” can stay exactly that tentative.
5. **Publish edits.** Run `apply DRAFT` to update the original and baseline together. On conflict, reconcile with the user’s changes and retry. Link only the original.

