Verdict: ready
Reviewed: 88d220c28fb0011c9f10616edf71f2488ea004eb

Round 1, December 3, 2026. The diff against main is one sentence in one file. `AGENTS.md:34` said "The same check runs on every pull request" and now says "The same check runs on every pull request into main". I read `AGENTS.md`, `REVIEW.md`, the diff, and main's copies of `.github/workflows/review.yml` and `scripts/check_reviews.py`.

No Important findings. One nit and two pre-existing notes.

## The claim, against the workflow and the script

- **The job runs only for a pull request into the default branch.** `.github/workflows/review.yml:44-47` gives the job three conditions: the head is in this repo, `github.event.pull_request.base.ref == github.event.repository.default_branch`, and an `edited` event counts only when it changed the base. A pull request into any other branch skips the job, so no `review` status is posted.
- **The workflow's own header says the same.** `.github/workflows/review.yml:3` reads "every pull request into main from a branch in this repo", and `.github/workflows/review.yml:7-8` reads "A pull request into another branch, or from a fork, gets no status from this job."
- **The script agrees.** `scripts/check_reviews.py:12-14` describes the GitHub run as "every pull request into main from a branch in this repo", and `scripts/check_reviews.py:69-71` sets the base to main whenever main's copy judges a pull request's checkout.
- **No other workflow runs the review check.** `.github/workflows/checks.yml:19` runs `scripts/check_brief.py` alone. That one does run on every pull request (`.github/workflows/checks.yml:6`), which is a different check from the one this sentence names.
- **The sentence now matches the other docs.** `README.md:88` and `reviews/README.md:3` already say "every pull request into main from a branch in this repo". `reviews/review-from-main-step-two.md:96` listed this `AGENTS.md` line as short of the code and waiting on the owner. This change closes that item.

The old sentence was wrong for a pull request into a branch other than main. The new one is right for it.

## How it reads

"The same check runs on every pull request into main, so no separate reviewer thread is needed." The sentence is plain and the conclusion still follows: `AGENTS.md:21` gives each thread its own branch and pull request, and the merge that needs the owner's go-ahead is the one into main (`AGENTS.md:53`).

## The gate

The diff touches `AGENTS.md`, which the reviewer file says to read first. It touches nothing under `scripts/`, `.github/` or `.claude/`, and not `REVIEW.md`: `git diff origin/main HEAD` over those paths is empty. Nothing in this change alters how the `review` status reaches success or how an output counts as reviewed.

## Findings

- **Nit. `AGENTS.md:34` leaves out "from a branch in this repo".** A pull request from a fork into main gets no status either (`.github/workflows/review.yml:45`), so "every pull request into main" is one qualifier short of `README.md:88` and `reviews/README.md:3`. Inside a project it holds as written, since `AGENTS.md:21` puts every thread on a branch in this repo. Adding the six words would make the brief match the other two files exactly.
- **Pre-existing. `docs/start-without-git.md:19`** says the script "holds any work without a ready review". It means pull requests into main and files in `out/`. `reviews/review-from-main-step-two.md:96` already named it.
- **Pre-existing. `AGENTS.md:59`** says each hard rule "is also a GitHub check on every pull request". The review rule at `AGENTS.md:64` is checked only on pull requests into main, as line 34 now says. The line was not part of this change.

## Checks

`AGENTS.md:32` names `python3 scripts/check_brief.py` and any tests in the repo. The repo has no test folder. Run on `88d220c`:

```
$ python3 scripts/check_brief.py AGENTS.md $(ls examples/*.md)
AGENTS.md: ok (5,692 of 16,000 characters, 5 of 5 headings)
examples/agency-client-reactivation.md: ok (2,363 of 16,000 characters, 5 of 5 headings)
examples/content-and-podcast.md: ok (2,344 of 16,000 characters, 5 of 5 headings)
examples/healthcare-lead-engine.md: ok (4,093 of 16,000 characters, 5 of 5 headings)
examples/real-estate-underwriting.md: ok (2,228 of 16,000 characters, 5 of 5 headings)
examples/recruiting.md: ok (1,984 of 16,000 characters, 5 of 5 headings)
examples/rfp-drafts.md: ok (2,019 of 16,000 characters, 5 of 5 headings)
examples/sop-playbook.md: ok (2,278 of 16,000 characters, 5 of 5 headings)
examples/website-and-search.md: ok (2,183 of 16,000 characters, 5 of 5 headings)
```

Before this file existed, `python3 scripts/check_reviews.py` printed "reviews/agents-into-main.md: missing. Commit the work, then run the reviewer subagent on this branch." and exited 1, which is the expected state for an unreviewed branch.

## What I could not check

- **No pull request is open for this branch yet**, so there was no description or pasted evidence to compare with these runs. The thread pastes the two commands above and their output when it opens one.
- **The owner's go-ahead.** `AGENTS.md:53` keeps any change to this file with the owner. The calling thread reports the owner decided this wording on December 2, 2026. Nothing in the repo records that decision, so I take it as reported. The merge into main still waits on the owner either way.
