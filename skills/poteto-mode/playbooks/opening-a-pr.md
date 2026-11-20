### Opening a PR

Use the [OpenClaw adapter](../references/openclaw.md) for tools and handoffs.

Use when the requested outcome includes publishing a PR. For a read-only investigation, a local fix, or an explicitly draft review, stop at the requested deliverable.

Work from a git worktree off trunk, and keep unrelated work out of it. Rebase into small, landable commits. Remove needless changes from the diff before commit.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`.

Stack follow-ups by base branch. Honor the requested draft/ready state; otherwise open ready for review. Use the bound publisher; distinguish acceptance from a confirmed PR URL. Opening a PR does not start a babysit.
