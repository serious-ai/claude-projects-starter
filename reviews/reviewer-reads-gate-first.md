Verdict: ready
Reviewed: 1ca04f83cab4f0ca2d3855b399f54ccdfde6bcc0

Round 2, December 1, 2026. This round covers only the fix commit, `git diff 0ec6a7cbeb52cfb62bc798bf42de8280f2f77f21 1ca04f83cab4f0ca2d3855b399f54ccdfde6bcc0` (three files besides this one), and the rewritten pull request description as it stood at 17:10 UTC. Round 1 reviewed `0ec6a7c` and posted no Important findings, four Nits and one Pre-existing note. The round 1 file is in this branch's history at `83f1d04`.

No Important findings. Round 1's Nits 1 to 3 landed in full and Nit 4 landed in part. Two new Nits follow, and neither needs another commit on this branch. The Pre-existing note from round 1 now has two reproduced cases behind it.

## How this was checked

- **Gate files first.** The fix commit touches `scripts/check_reviews.py` and the reviewer file, so under the new sentence at `.claude/agents/reviewer.md:9` those two were read before anything else. `.github/` is unchanged since round 1.
- **Locally.** `python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/`. `python3 scripts/check_reviews.py` before and after this file was rewritten. The two cases under Pre-existing, each in a throwaway clone of this branch that was deleted afterwards, with the workflow step's own success, pending and failure rules and the environment GitHub sets for a pull request. macOS, bash 3.2, BSD grep.
- **Live.** The pull request description, the workflow run on the new head commit (46699074832) and the statuses on that commit, read on December 1, 2026.

## Round 1 nits

1. **"Pass without a ready review."** Landed. `.claude/agents/reviewer.md:9` now rates "a change anywhere in the diff that lets the `review` status reach success, or an output count as reviewed, without a ready review of the work as it stands". That no longer collides with the pending state at `reviews/README.md:3`, and it covers a change that drops the stale test at `scripts/check_reviews.py:85-91`.
2. **"The only check."** Landed. The sentence now says no automated check covers these files. The brief check does read `AGENTS.md` (`.github/workflows/checks.yml:21-22`), but with the pull request's own copy of the script, so the sentence holds.
3. **The reviewer's own instructions.** Landed, and widened. The list is now anything in `scripts/` or `.github/`, the reviewer file, `REVIEW.md` and `AGENTS.md`. "This reviewer file" names no path, so the sentence reads the same in a copy whose reviewer file has another name.
4. **The description.** Landed in part.
   - The evidence, deleted and decisions parts are there, and "at once" is gone from the shared set sentence. No file here defines the shared set, as before.
   - The Evidence part pastes no command and no output. `.github/pull_request_template.md:5-11` and `AGENTS.md:31` ask for both. It points to this file for the review check's output, and `AGENTS.md:33` asks for that output in the pull request once this file is committed. The nine `ok` lines from the brief check are not in it either.

## The fix commit

- **`scripts/check_reviews.py` changed in its docstring only.** Lines 4 and 17-19. With the docstring set aside, the parsed code at `0ec6a7c` and at `1ca04f8` is identical, so the gate behaves as it did in round 1.
- **The docstring and `reviews/README.md:3` now say the same thing as the reviewer file.** Both say a pull request runs its own copy of everything in `scripts/` and `.github/`, and that a reviewer reads any change there first. `.claude/agents/reviewer.md:9` tells the reviewer to do that. The reviewer's list is wider than the two docs by three files, which is the safe direction.
- **Nothing in the diff lets `review` reach success without a ready review.** No code changed, and the workflow is untouched.
- **Nothing private** in the fix commit, its message or the description as read at 17:10 UTC. No em dash and no semicolon in the added prose.

## The description's new claims

- **A new `scripts/subprocess.py` reaches `review` success with no review.** Reproduced. See Pre-existing 1.
- **An edit to a script the check job runs before the gate can do the same.** Reproduced with `scripts/check_brief.py`. See Pre-existing 1.
- **"The round 1 reviews found" this.** Not traceable here. This repository's round 1 review did not raise it, so the source is a review somewhere else. The finding itself holds, as the two runs below show.
- **`scripts/check_reviews.py` and `reviews/README.md` are byte-identical across the five copies.** True in the five checkouts this review could read. Each was clean, each head matched its pushed branch, and the two files had the same SHA-256 in all five. The new sentences in the reviewer file are also word for word the same in all five. A reader of this repository alone can't repeat that check.
- **It narrows the gap and does not close it.** True. See Pre-existing 1.

## Important

None.

## Nit

1. **The workflow comment still names the old scope.** `.github/workflows/checks.yml:30-31` says a pull request runs its own copy of "this step and the script". `reviews/README.md:3` and `scripts/check_reviews.py:17-19` now say everything in `scripts/` and `.github/`. The comment is still true and only narrower. It can wait for the next change to the workflow.
2. **The list stops short of `CLAUDE.md` and the rest of `.claude/`.** `.claude/agents/reviewer.md:9`. A reviewer run loads the branch's root `CLAUDE.md` along with `AGENTS.md` (`AGENTS.md:66` names both as what a thread knows), and it may also load settings or other agent files under `.claude/`, which this round did not test. The rating sentence covers a change anywhere in the diff, so the list only decides what gets read first. Naming `.claude/` and `CLAUDE.md` would complete it.

## Pre-existing

1. **A pull request can reach `review` success with no reviewer run, in more ways than round 1 listed.** Both runs below started from this branch with its review file removed, where the step posted `pending`.
   - A new `scripts/subprocess.py` of three lines that prints `reviews: ok, shadowed` and exits 0. Python puts the script's own folder first on its import path, so `scripts/check_reviews.py:28` imports that file in place of the standard module. The step read `reviews: ok, shadowed` and set `success`, with no file for the branch in `reviews/`.
   - Four lines added near the top of `scripts/check_brief.py` that write `reviews/<branch>.md` with a ready verdict and the current commit. The brief step runs before the gate in the same checkout (`.github/workflows/checks.yml:21-23`). After it ran, the gate printed `reviews: ok, Fable review ready for` the commit and the step set `success`. The review file was never committed.
   - Both were run locally and not on a real runner. On a runner the checkout is the merge commit, so the second case would need the pull request's head commit, which that checkout also holds.
   - The new sentence covers both when a thread runs the reviewer. For a thread that skips it, the hold is still the owner reading the diff before the merge (`AGENTS.md:52`). Running the gate from the base branch's copy of `scripts/` would close this, and that is a larger change than this pull request.

## Checked and found fine

- **The brief check passes.** Nine `ok` lines and exit 0, starting `AGENTS.md: ok (5,375 of 16,000 characters, 5 of 5 headings)`, the same as round 1.
- **The review check went stale when it should have.** With the round 1 file in place, `python3 scripts/check_reviews.py` printed `reviews/reviewer-reads-gate-first.md: reviewed 0ec6a7c, but .claude/agents/reviewer.md, scripts/check_reviews.py changed since. Re-run the reviewer.` and exited 1. With this file in place it prints `reviews: ok, Fable review ready for 1ca04f8` and exits 0.
- **The statuses match.** The new head commit has one status, `review`, pending, "Waiting for a Fable review of 1ca04f8", posted by the GitHub Actions app. Run 46699074832 ended in success.

## Not checked

- Whether a reviewer run on some later pull request follows the new sentence. This round did, on this branch, and that is one run by the reviewer that suggested most of the wording.
- The description after 17:10 UTC. It was edited twice while this round ran.
