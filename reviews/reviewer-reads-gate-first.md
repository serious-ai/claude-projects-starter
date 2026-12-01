Verdict: ready
Reviewed: 0ec6a7cbeb52cfb62bc798bf42de8280f2f77f21

Round 1, December 1, 2026. This round covers the one commit on the branch against main, which changes one line, `.claude/agents/reviewer.md:9`, and the description of pull request 6. Read with `AGENTS.md` and `REVIEW.md`. The diff touches neither `scripts/check_reviews.py` nor `.github/workflows/`, so the new sentence had nothing to send this review to first.

No Important findings. The new sentence says what the three gate docs promise, and before this change no file the reviewer is told to read said it. Four Nits and one Pre-existing note follow. The note is the one to keep in mind: the hole those docs describe stays open, and the description does not claim to close it.

## How this was checked

- **Locally.** `git diff origin/main...HEAD` after a fresh fetch (main is at `1016edf`, which is also the branch's base). `python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/`. `python3 scripts/check_reviews.py` before and after this file was written.
- **Live.** The pull request, its one workflow run (46697290998) and its log, the statuses on the head commit, and the required checks on main, all read on December 1, 2026.
- **By reading.** `reviews/README.md`, the docstring of `scripts/check_reviews.py`, the comment in `.github/workflows/checks.yml`, the version of `.claude/agents/reviewer.md` on main, and the three earlier reviews in this folder.

## The description's claims, one by one

- **The gate's three docs say a pull request that edits the gate is caught by its reviewer, who reads those changes first.** True for all three, with one small difference. `reviews/README.md:3` says "its reviewer reads those changes first". `scripts/check_reviews.py:17-19` says "a reviewer reads any change to them first". `.github/workflows/checks.yml:30-31` says "its review reads any change to them" and has no "first".
- **"Nothing told the reviewer to do that."** True. On main, `.claude/agents/reviewer.md:9` ends at "For an output, read the file." The reviewer is sent to `AGENTS.md` and `REVIEW.md`, and a search of both for the script, the workflow and "first" finds no such line. `reviews/review-gate-any-branch.md:26` raised the same gap on November 30, 2026.
- **"This adds it to step 1 of the reviewer subagent."** True. The diff is one line, 1 added and 1 removed, and the three new sentences sit at the end of step 1.
- **"A pull request runs its own copy of `scripts/check_reviews.py` and the workflow."** True. `.github/workflows/checks.yml:6` uses the `pull_request` event and lines 15-17 check out with no ref. The log of run 46697290998 shows the checkout of `refs/remotes/pull/6/merge`, the merge of `0ec6a7c` into `1016edf`, so the script that ran was the pull request's own.
- **"The reviewer now reads any change to those files first and rates a change that lets work pass without a ready review as Important."** This matches the text at `.claude/agents/reviewer.md:9`. Nit 1 is about how far those words reach.
- **"The reviewer file is in the starter's shared set, so the same line lands in every copy at once."** Not checkable from this repository. See Nit 4.

## Does the line back the docs

Yes, for a pull request that gets a review. The docs name the script and the workflow. The new sentence names `scripts/check_reviews.py` and anything in `.github/workflows/`, which is a little wider than the docs and covers a second workflow file that posts the `review` status itself. "Touches" covers a deletion. The rating fits `REVIEW.md:13`, where Important is what blocks a merge.

The sentence reads in order with the rest of step 1. It comes after the sentence about outputs, and "the diff" can only mean the branch case, so nothing is confused by the placement. The frontmatter and steps 2 to 4 are unchanged.

## Important

None.

## Nit

1. **"Pass without a ready review" is both wider and narrower than the gate's own terms.** `.claude/agents/reviewer.md:9`.
   - Wider: `reviews/README.md:3` and `.github/workflows/checks.yml:24-25` say the run passes by design while the review is missing, with the status pending. Read word for word, the new rule would rate as Important the kind of change that made it so, one that lets a run pass while the review is missing and the status stays pending.
   - Narrower: `reviews/README.md:3` says success comes only once a ready review covers the head commit. A change that drops the stale test at `scripts/check_reviews.py:85-91` leaves a ready review in place, so "without a ready review" does not name it.
   - Wording that holds both: "A change that lets the `review` status reach success, or an output count as reviewed, without a ready review of the work as it stands is Important."
2. **"This review is the only check on them" says too much.** `.claude/agents/reviewer.md:9`. The owner's go-ahead on every merge is a second check (`AGENTS.md:52`), and it is the one that still stands when no reviewer was run. "No automated check covers them" would be accurate.
3. **The trigger list leaves out the reviewer's own instructions.** `.claude/agents/reviewer.md:9`. The reason the sentence gives, that the pull request runs its own copy, also holds for `.claude/agents/reviewer.md` and `REVIEW.md`. A thread runs the reviewer from its branch, so a pull request that edits either file is reviewed under its edited version. This branch is an example: its one changed file is the reviewer file, and this review followed the branch's copy. Adding the two files to the list would cover a change that loosens the rules but leaves the new sentence in place. A change that removes the sentence is held only by the owner reading the diff.
4. **Two things in the pull request description.**
   - It has one of the template's four parts. `.github/pull_request_template.md:5-19` and `AGENTS.md:62` ask for the evidence, what was deleted and the decisions for the owner, and `AGENTS.md:31` asks for the brief check's command and output. The description has none of these. The evidence to paste is the nine `ok` lines from the brief check, the `review` status on the head commit, and the output of `python3 scripts/check_reviews.py` once this file is committed. Nothing was deleted and nothing waits on the owner, and the template asks for "nothing" and "none" to be written. An earlier review rated the same gap a Nit (`reviews/review-status-waits.md:65-67`).
   - The last sentence rests on something a reader of this repository can't see. No file here defines a shared set. The tooling behind it lives outside this repository. It was read for this review, and it lists `.claude/agents/reviewer.md` among the files that must match between the starter and each copy. It compares the two and reports a difference, and it writes to neither repository. So the line reaches a copy only through a change made in that copy, and "lands in every copy at once" describes a plan this pull request can't show.

## Pre-existing

1. **A pull request that rewrites the gate can still reach success with no reviewer run at all.** `.github/workflows/checks.yml:41-46` sets success on the script's exit code alone, and a pull request runs its own script, so a replacement that prints one line and exits 0 posts `review` success with no file in `reviews/`. `reviews/review-gate-any-branch.md:20` and `:26` recorded this on November 30, 2026, and neither the script nor the workflow has changed since. The new sentence acts only when a thread runs the reviewer. For a thread that skips the reviewer, the hold is still the owner reading the diff before the merge (`AGENTS.md:52`). Read from the files, not run again this round.

## Checked and found fine

- **The brief check passes.** `python3 scripts/check_brief.py AGENTS.md` plus the eight example files prints nine `ok` lines and exits 0, starting `AGENTS.md: ok (5,375 of 16,000 characters, 5 of 5 headings)`. The log of run 46697290998 shows the same nine lines. The description pasted no evidence to compare against (Nit 4).
- **The review check behaves as documented on this branch.** Before this file existed, `python3 scripts/check_reviews.py` printed `reviews/reviewer-reads-gate-first.md: missing. Commit the work, then run the reviewer subagent on this branch.` and exited 1. The run log prints the same line, then `review status on 0ec6a7cbeb52cfb62bc798bf42de8280f2f77f21: pending`. With this file in place the same command prints `reviews: ok, Fable review ready for 0ec6a7c` and exits 0.
- **The statuses match.** The head commit has one status, `review`, pending, "Waiting for a Fable review of 0ec6a7c", posted by the GitHub Actions app. The `check` run ended in success. Main requires `check` and `review`, each pinned to the GitHub Actions app, and the rule applies to administrators.
- **Only one file changed.** `git diff --name-status origin/main...HEAD` lists `.claude/agents/reviewer.md` and nothing else. `scripts/` and `.github/` are unchanged.
- **Nothing private** in the added line, the commit message or the description. The commit's author address is a GitHub no-reply address. No em dash and no semicolon in the added prose.

## Not checked

- Whether a reviewer run follows the new sentence when a diff does touch the gate. This diff doesn't, so the sentence has not yet been exercised. The first pull request that edits `scripts/check_reviews.py` or the workflow will show it.
- Whether the copies of this starter have the same line. They are outside this repository.
