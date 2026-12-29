# Git worktrees

- Agent tools make them in their own folders as well as inside repos: `<repo>/.claude/worktrees`, `~/.gemini/antigravity/worktrees`.
- One made from WSL looks broken from Windows, and the reverse, because Git records absolute paths. Judge and remove it from the side that made it. `git worktree prune` from the wrong side drops the records of healthy ones.
- **`git worktree remove` can delete live files outside the worktree.** On Windows, Git 2.53 followed a junction inside an ignored folder and emptied its target, without `--force` or a warning. Unlink junctions first.
- It also deletes ignored files silently, such as `.env`, local databases and results.
- Removing a worktree keeps its branch, so unpushed commits survive unless HEAD is detached.
- Squash-merged branches look unmerged to Git. Check for a merged PR.
- A worktree may belong to an agent session the user still has open.
