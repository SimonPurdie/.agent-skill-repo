---
name: new-project
description: Set up a new project folder with a private GitHub repository, default AGENTS.md, and HBOX registration.
---

1. **AGENTS.md.** If the project has no root `AGENTS.md`, copy [the default template](assets/AGENTS.md) there verbatim.
2. **HBOX.** Where available, follow the HBOX integration skill to validate and register the project folder. For a basic entry, set the project name and `"defaultAction": "folder"` in `.hbox/entry.json`.
3. **GitHub.** Commit and push the setup, using `main` for a fresh repository. Default `origin` to a private `SimonPurdie/<folder-name>` repository. Verify its visibility and that the upstream commit matches `HEAD`. If `gh` has no login, check Git Credential Manager for the intended account before asking for sign-in.
