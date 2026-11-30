Verdict: changes needed
Reviewed: dacefbd58ee22875e4dd14c476421dfcb31ca8a6

Round 1, November 30, 2026. This round covers the one commit on the branch against main (six files, 37 lines added, 19 removed), read with `AGENTS.md`, `REVIEW.md` and the pull request description.

The hole the change names is closed. A pull request whose head branch is called `main`, `master` or `HEAD` now waits on `pending` like any other, an empty head name fails, and a push to main still passes. The change also says this was the one way to reach `success` with no review, and writes "every pull request" into four files. A run shows two more ways, and one new sentence is wrong for pull requests from forks. Two Important findings, four Nits and two Pre-existing notes follow.

## How this was checked

- **Locally.** The step at `.github/workflows/checks.yml:36-53` was taken as committed and run under `bash -e` against the committed `scripts/check_reviews.py` in a throwaway clone. Each pull request case checked out a real merge commit of the head into the base, the way the runner does, with the environment GitHub sets (`GITHUB_ACTIONS`, `GITHUB_EVENT_NAME`, `GITHUB_HEAD_REF`, `PR_HEAD_SHA`, `SHA`) and a stand-in for `gh` that records its arguments and can refuse. This ran on macOS with bash 3.2.57 and BSD `tail`, `cut` and `grep`.
- **Live.** The GitHub API for this pull request, the statuses on its head commit and on main, the run list, the log of run 46531575452 and branch protection on main, all read on November 30, 2026.
- **By reading.** GitHub's "Events that trigger workflows" page, its plans page, its commit status API page and the README of the checkout action at v4, read on November 30, 2026.

## Important

1. **A pull request can still take `review` to success with no review read, because it runs the gate out of its own tree.** The job checks out the pull request's merge commit (`.github/workflows/checks.yml:15-17`), so the folder test at `scripts/check_reviews.py:52` and the script itself both come from the pull request. The new text says otherwise in five places: `reviews/README.md:3` ("Every pull request gets this check"), `README.md:88` ("Holds every pull request"), `.github/workflows/checks.yml:28-29` ("Every pull request is checked"), `scripts/check_reviews.py:12-13`, and the description's "Closes the one way". This is one pattern with two places. Both were run with head branch `feature-x`, a real merge checkout and no review file written.
   - **The pull request removes `reviews/`.** `scripts/check_reviews.py:52` is false, the branch check never runs, lines 87-88 exit 0, and `.github/workflows/checks.yml:42-43` posts `success` with the description "nothing to review (no out/ or reviews/ folder)". Renaming the folder to `reviews-old`, or replacing it with a file, gives the same result. With an `out/` folder holding one ready review the description is "1 out/ file(s) with a ready review". `reviews/README.md:5` says the folder being there turns the check on, and a pull request can take it away for itself and for every pull request after it. This needs the same write access as the hole this change closes, and it works on a pull request into main.
   - **The pull request edits `scripts/check_reviews.py` or the workflow step.** One commit that replaced the script with a single print line posted `success` with "Fable review ready for 0000000". The earlier review on main listed this as pre-existing. It is listed here because the sentences added in this change now say every pull request is held.

   Either of two things resolves it: a change so that a pull request can't switch off or rewrite its own gate, or wording in those five places that says what the check can't hold and leaves those diffs to the owner to read.

2. **The new text names a fork's `main` as covered, then describes a status a fork pull request never gets.** `reviews/README.md:3` and `scripts/check_reviews.py:13`. The README sentence goes on to say the workflow posts the status, that it is pending while the review is missing, and that the run passes. For a pull request from a fork none of the three holds. GitHub's events page says "The `GITHUB_TOKEN` has read-only permissions in pull requests from forked repositories", and the `permissions` block at `.github/workflows/checks.yml:11-13` can't raise that. The post at lines 50-51 is refused, the step exits 1, `check` fails and no `review` status exists. With the stand-in `gh` refusing and the head name set to `main`, the script printed its "missing" line, the post got a 403 and the step exited 1. It fails closed, so a fork pull request can never show `success`. It is rated Important because the sentence is new in this change, the goal asks the docs to be right about pending and failure, and forks are how outside changes reach a public repository. One clause fixes it. This finding rests on GitHub's page and the stand-in run, since the repository has no forks to run it on.

## Nit

1. **A push run and a pull request run can post to the same commit.** `.github/workflows/checks.yml:34` and `scripts/check_reviews.py:85`. It takes a pull request whose head is this repository's own `main`, into some other protected base. Each push to main then starts both runs on one commit. Run on the same sha, the push case posted `success` ("no branch review read") and the pull request case posted `pending`. GitHub shows whichever lands last. A pull request into main can't have this head, so the documented setup is not affected.
2. **"A force-push that drops the reviewed commit reports failure" holds only when the checkout no longer has that commit.** `scripts/check_reviews.py:72` tests that the commit exists in the checkout, not that it sits on the branch. With the branch rewritten and the reviewed commit still present in the clone, the step posted `pending`. The checkout action's README says `fetch-depth: 0` (`.github/workflows/checks.yml:15-17`) fetches all history for all branches and tags, so on a runner the commit stays present while any other branch or tag holds it. That last step is a read, not a run. The sentence is at `reviews/README.md:3`, `README.md:88` and `.github/workflows/checks.yml:25-27`. Both outcomes block the merge.
3. **No doc says what a push to main reports, and one sentence reads as if it can't be success.** `reviews/README.md:3` says a push to main reads no branch review, then says "Success comes only once a ready review covers the head commit". A push to main posts `success` on the main commit with the description "no branch review read (only pull requests need one)", with no review read. `scripts/check_reviews.py:13` and `.github/workflows/checks.yml:27-28` stop at the same point. Scoping the sentence to a pull request and naming the push result would make it true.
4. **Three things in the pull request description.**
   - "Byte-identical to the starter's copies" and the heading "Also in this repo" read as written for a copy. This repository is the starter.
   - The live evidence comes from a private copy and can't be checked from here. The old-script table beside it does reproduce: `main`, `master` and `HEAD` exit 0, `some-branch` exits 1, and the old step with head `master` posts `success`.
   - The new-script table gives results with no command. `.github/pull_request_template.md:5-11` asks for the exact commands.

## Pre-existing

1. **The check can't tell who wrote the review.** `scripts/check_reviews.py:67-72` reads the first line and the `Reviewed:` line and nothing else. A thread that writes those two lines itself gets `success`. `AGENTS.md:63` is the only hold on that.
2. **A commit status can be posted by anyone with push access.** GitHub's status API page says so. Main here accepts `review` only from GitHub Actions (the rule lists `check` and `review`, each pinned to that app, and applies to administrators). `README.md:51` and `SETUP.md:36` tell a copy's owner to pick `review` and say nothing about its source. A rule that accepts any source would let a direct post of `success` through. Which source GitHub's settings page selects by default was not checked.

## What held

- **The description's eleven rows reproduce**, state and description both. Head `main`, `master`, `HEAD` and `feature-x` with no review post `pending`. An empty head name posts `failure` with the new message. A push to main posts `success` with "no branch review read (only pull requests need one)". Head `main` with a ready review posts `success` with "Fable review ready for" the head commit. A stale review posts `pending`, a changes-needed review posts `failure`, a `Reviewed:` commit missing from the checkout posts `failure`, and a push with `out/` and `reviews/` posts `success` with both parts in the description.
- **The pending and failure split is unchanged.** The diff adds one problem string and edits none. The new string does not match the pattern at `.github/workflows/checks.yml:44`, so it posts `failure`.
- **Local runs.** On `main`, on `master` and on a detached HEAD the script prints "no branch review read (only pull requests need one)" and exits 0. On this branch it exits 1 with the "missing" line.
- **A real runner.** Run 46531575452 on this head printed `reviews/review-gate-any-branch.md: missing.` and `review status on dacefbd58ee22875e4dd14c476421dfcb31ca8a6: pending`, and the job passed. The one status on the commit is `review`, `pending`, "Waiting for a Fable review of dacefbd".
- **Pending and failure in the docs, for a branch inside the repository.** `reviews/README.md:3`, `README.md:88`, `docs/start-without-git.md:19` and `.github/workflows/checks.yml:24-27` match the runs above, apart from Nit 2.
- **A push to main behaves as before.** The step posts `success` and the job passes. The description is the new text, which is true where the old "Fable review ready" was not. What the docs say about it is Nit 3.
- **Branch protection.** GitHub's plans page lists protected branches in private repositories under Pro and Team and under neither Free plan, which matches `README.md:51`, `SETUP.md:36`, `reviews/README.md:3`, `docs/start-without-git.md:19` and `.github/workflows/checks.yml:29-31`. No file still states the rule as a fact about a copy. `README.md:51` and `SETUP.md:36` hand the step to the owner.
- **The brief check passes.** Nine `ok` lines, starting `AGENTS.md: ok (5,375 of 16,000 characters, 5 of 5 headings)`, locally and in the run log.
- **Nothing private** in the diff, the commit message or the description. No em dash and no semicolon in the added prose.

## Limits

- The fork behaviour rests on GitHub's documentation and a stand-in run, not on a real fork.
- The new push-to-main description has not run on a real runner here. The first push to main after the merge will show it.
- The description's Vale result was not re-run, since the style is not in this repository.
- The local runs used macOS bash 3.2.57 and BSD `tail`, `cut` and `grep`. Line 43 uses nothing that differs on the runner, and the one path the real runner took matched the local result.
