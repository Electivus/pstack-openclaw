### Worktree and simulator cleanup

Use the [OpenClaw adapter](../references/openclaw.md) for tools and handoffs.

1. Snapshot and audit. Record `df -h /`, then run `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]` (principle-build-the-lever). Without `-b` it checks `MERGED` against `origin/HEAD`, so pass `-b origin/<branch>` when PRs target another branch. It reads actual paths from git and reports size, age, merge/PR state and uncommitted work.
2. Cross-check candidates with sessions_list scoped to the project and workspace, including retained, pinned and active sessions. Consult bounded sessions_history for uncertain ownership. Missing visibility does not prove disuse.
3. Hold managed worktrees still associated with a session. Inspect tracked, untracked and ignored files, unmerged commits and detached heads before removing anything.
4. Within the authorized cleanup set, use git worktree remove for clean, unused unmanaged trees whose commits are retained. Do not force removal on failure. Re-list worktrees and compare disk usage.
5. For simulator or cache cleanup, inventory sizes first; remove only the named disposable artifacts in scope.

This is the one playbook that deletes user state with no code review to catch a slip, so the gates above are the review.

**Reply:** `df -h /` before and after with space reclaimed, the worktrees pruned, and a one-line reason for each held back (in-use by which chat, or uncommitted work).
