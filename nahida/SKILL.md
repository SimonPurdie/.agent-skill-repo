---
name: nahida
description: Ask for project feedback in Nahida using choices, images, interactive examples or passage comments. Use when these make answering easier or the user requests Nahida.
---

# Nahida

Use the project's Feed for questions and feedback. The user sends replies back through chat. Follow the task they asked for. Opening a file or receiving feedback does not imply maintaining notes or starting a brainstorm.

## Choose how to ask

**Would it help to see it, try it or change it?**

Stay in chat when words are enough. Use the Feed when controls save effort or an example would help the user judge an idea. Give them the smallest useful thing to react to. Put the full question in one place. If they might miss an Item, point to it briefly in chat.

Suppose you're exploring how a jump should feel.

- To propose a floatier jump, offer a reaction.
- To compare three jumps, attach a playable **Artifact** with three labelled presets and offer matching choices. The user can play as much as they like. Only their choice and comment come back.
- To let them tune the jump, make the playable demo itself a **custom response**. Let them adjust gravity and jump speed, try the result and choose which settings to send.

Use the same distinction for a layout preview versus a rearrangeable layout, or a colour study versus a palette picker. Build just enough to answer the question.

## Start or resume

Use the project root (normally the Git root). Create .nahida/feed/ and .nahida/artifacts/ there as needed. Paths below are relative to .nahida/. The app records events in history.jsonl. Check the Feed and History as needed on resume. Use UTF-8.

Append the absolute Windows path of the project directory on its own line to %USERPROFILE%\.nahida\recent.txt. Create missing parents, preserve other entries and end with a newline. Duplicate paths are fine. From WSL, get the Windows profile with powershell.exe -NoProfile -Command '$env:USERPROFILE' and use wslpath -u for the registry and wslpath -w for the project. Registration works while Nahida is closed.

To initialise the Workspace with an existing file, write its project-relative path with forward slashes (e.g. docs/design.md) to workspace.txt. Do this when setting up a file for the user, leaving their later file choices to them. A project needs no document. Use ordinary UTF-8 text files up to 2 MiB. Hidden paths, links and dependency/build folders are excluded.

## Publish an Item

Write any assets first, then publish the question as a file such as `feed/jump-feel.json`. Use a short unique filename stem as the Item ID. Revise the same file to clarify an active question. Give each new question or follow-up a fresh ID. History keeps answered and dismissed IDs out of the active Feed.

```json
{
  "prompt": "Try the three jumps. Which feels right for crossing the rooftops?",
  "format": "single",
  "options": ["Snappy", "Balanced", "Floaty"],
  "artifacts": ["jumps/index.html"]
}
```

Only `prompt` is required for a text Item. Nahida sorts by file creation time unless you supply an ISO timestamp in `created`. Every format accepts a comment on its own or alongside a response.

| Format | Use for | Include |
| --- | --- | --- |
| `text` (default) | An open question, often about an Artifact | The prompt alone or with attachments |
| `reaction` | One proposal | Nahida supplies 👍 and 👎 |
| `single` | One of several alternatives | `options` with distinct, nonempty labels |
| `multiple` | Ideas the user can combine | `options` as above |
| `custom` | A reply best expressed through interaction | `src` pointing to a local HTML page |

Any format can attach images or HTML pages in `artifacts`. Both `artifacts` and `src` use paths relative to `artifacts/`. Use relative links within HTML pages. Check that the referenced files exist and the controls work before inviting the user to try them.

Nahida automatically sizes embedded HTML up to 60% of the window height. Use `<!doctype html>` and let content determine the body height. For games, canvases or viewport-based layouts that need a specific height, set a positive integer such as `"height": 420` on the Item. This sets the initial height in pixels for all its HTML frames, overriding the automatic cap. Users can resize frames and scroll inside them.

## Build a custom response

Nahida listens for reply text from the `src` frame only. It supplies the prompt, comment field, dismissal and copying. Send a self-contained answer when the user makes a selection, or an empty string to clear it. For example, a `custom` Item asking for a night sky colour could set `"src": "sky/index.html"` and use this page.

```html
<label>Night sky <input id="sky" type="color"></label>
<script>
const picker = document.querySelector('#sky')
picker.oninput = () => parent.postMessage({type: 'response', value: picker.value}, '*')
window.onmessage = ({data}) => {
  if (data.type === 'restore' && data.value) picker.value = data.value
}
</script>
```

Nahida sends the last response text on frame load. Restore the controls from it where possible. Keep transient state such as a trial jump inside the page. For an experiment with many adjustments, offer a “Use these settings” button that sends labelled values with units.

## Work from replies

**TO PROMPT** copies replies and passage comments to the clipboard. Nahida marks copied Items answered immediately. The user can edit the text before sending it in chat. Work from the message they send. A copy event alone establishes no design decision, and a dismissal supplies no answer.

- **Item replies** start with `[id]` and the prompt. Read the response and comment together. A single message may cover several Items and add new thoughts.
- If context is missing, look up the exact Item ID in the project's `.nahida/history.jsonl`. Match the prompt to the Item snapshot in the relevant copy event. Inspect its options and follow `src` and `artifacts` under `.nahida/artifacts/` as needed. History stores paths, so files may have changed or disappeared. The user's chat message takes precedence over copied text. Ask only if a material ambiguity remains.
- Users can choose **All → Restore to Feed** on a dismissed Item. A restore event reactivates it without erasing the dismissal.
- **Passage feedback** quotes the original selection. Locate it in the named project file and account for intervening edits. Check for concurrent changes before writing and preserve them.
