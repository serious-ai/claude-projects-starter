Verdict: ready
Reviewed: d74af3e866ac65ed00beca5d4b3623ce593fcbb6

Round 1, December 15, 2026. Diff read: `.github/workflows/review.yml`, `scripts/check_reviews.py`, `reviews/README.md`, `README.md`, `docs/start-without-git.md`. No change to `AGENTS.md`, `REVIEW.md`, `.claude/agents/reviewer.md` or any other workflow.

## What I checked

- **Faithful port.** The added and removed lines in `scripts/check_reviews.py`, `.github/workflows/review.yml` and `reviews/README.md` are identical to serious-ai/apa-impact-challenge PR 27 (head `045eb29`, compared hunk by hunk). All three files on this branch are byte-identical to that PR's head, and starter main's copies are byte-identical to APA main's, as the description says. `README.md` and `docs/start-without-git.md` differ from APA's on purpose (the APA review's Nit 1).
- **Success still needs a ready review of the head.** The script exits 0 only when `problems` is empty (`scripts/check_reviews.py:141-142`). Every changes-needed path appends a line (`:74`, `:76`, `:131`, `:133`). `:118` lets through only an exact `Verdict: ready` or a changes-needed prefix, and only `:137` (exact ready, no stale files) adds no problem. A first line such as `Verdict: changes needed, actually ready` gives pending, never success. `Verdict: Ready` gives failure.
- **The pending pattern can't swallow a real failure line.** The new alternative at `.github/workflows/review.yml:86` is anchored at the end and begins with `: `. Every failure line ends in fixed text that doesn't match it. Branch names can't hold `:`, spaces or newlines, so `reviews/<branch>.md` lines can't be steered. I tried an `out/` file named `x: changes needed, waiting for the fixes and a re-review..md` and one with that text then a newline in its name: both failure. `out/` owner-decides next to a branch waiting line: failure.
- **No new privilege.** `review.yml` still runs only main's `gate/scripts/check_reviews.py` with `python3 -I` and reads `pr/`. No new step, and nothing else names `review-gate` or `REVIEW_APP_KEY`.
- **Replay.** I ran the workflow step against this branch's script in throwaway repos (`/tmp/gt/cases.sh`) and got the description's eleven rows: no review pending, ready at head success, ready then code pending, changes needed at head pending, changes needed plus fixes pending, round 3 at head failure, round 3 plus fixes pending, no verdict failure, changes needed with a bad `Reviewed:` failure, empty file failure, `reviews/` deleted failure.
- **Description claims.** lead-engine PR 75 exists ("Stop failure emails from the review gate mid-review", open). "Pending still blocks the merge" holds here: main's branch protection requires `review` from app 6032946 (`gh api repos/serious-ai/claude-projects-starter/branches/main/protection`).
- `python3 scripts/check_brief.py` prints `AGENTS.md: ok (5,692 of 16,000 characters, 5 of 5 headings)`.

## Important

None.

## Nit

1. `README.md:88` and `reviews/README.md:3` don't list every failure. A changes-needed review with no `Reviewed:` line, or one that isn't a full 40-character sha (my `deadbeef` case, the description's "changes needed, bad Reviewed" row), fails at `scripts/check_reviews.py:120-121`. The docs name only "a commit a force-push dropped". `review.yml:14-15` has the same gap. "a missing or bad `Reviewed:` line" would cover both.
2. For outputs, round three has no "fix pushed after it" escape. `scripts/check_reviews.py:73-74` fails an `out/` review that says owner decides on every run until the confirming pass rewrites it, since an output review names no commit. `README.md:88`, the comment at `scripts/check_reviews.py:37-40` and the docstring at `:12-13` describe only the branch behavior. (Carried from the APA review's Nit 3.)
3. `review.yml:87` posts "Waiting for an independent review of <sha>" for a changes-needed review too, so the pull request's checks read as if no review exists. The real line is only in the run log. (Carried from the APA review's Nit 2.)

## Pre-existing

1. The older pending alternative `': (missing|no review)\. '` at `.github/workflows/review.yml:86` isn't anchored. An `out/` file whose name contains `: no review. ` turns its own failure line into pending. It only downgrades failure to pending and never reaches success. (Also noted in the APA review.)
