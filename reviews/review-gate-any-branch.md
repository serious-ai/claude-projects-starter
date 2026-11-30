Verdict: ready
Reviewed: 8c8b2acaed7a2f136012bd1f89f08e4b6768bd02

Round 2, November 30, 2026. This round covers only the fix commit, `git diff dacefbd58ee22875e4dd14c476421dfcb31ca8a6 8c8b2acaed7a2f136012bd1f89f08e4b6768bd02` (five files besides this one), and the updated pull request description. Round 1 reviewed `dacefbd` and posted two Important findings, four Nits and two Pre-existing notes.

No Important findings. Both round 1 findings are resolved, one half by code and the rest by wording that now says what the check can't hold. Three Nits follow.

## How this was checked

- **Locally.** The step at `.github/workflows/checks.yml:39-56` is unchanged since round 1 (`diff` of the two extracted scripts finds nothing). It was run under `bash -e` against the new `scripts/check_reviews.py` in a throwaway clone, with a real merge commit checked out for each pull request case, the environment GitHub sets (now with `GITHUB_BASE_REF`), a remote-tracking ref for the base, and a stand-in for `gh`. macOS, bash 3.2.57, BSD `tail`, `cut` and `grep`.
- **Live.** The log of run 46531575452 and the pull request description, read on November 30, 2026.
- **By reading.** GitHub's variables page for `GITHUB_BASE_REF`, read on November 30, 2026.

## Important

None. The two round 1 findings:

1. **A pull request can take `review` to success with no review read.** Resolved.
   - **Removing `reviews/`.** Fixed in code at `scripts/check_reviews.py:57-61`. A pull request that deletes the folder, renames it, swaps it for a file, or deletes it while `out/` holds a ready review now posts `failure` and fails the job, with "reviews/ is gone on this pull request, but" the base "has it". The head name `main` gives the same result. The new line does not match the pending pattern at `.github/workflows/checks.yml:47`, so it can't post `pending`. A symlink named `reviews` is read as the folder and posts `pending`.
   - **Editing the script or the workflow step.** Not closed, and no longer claimed closed. A one-line replacement script still posts `success`. `reviews/README.md:3`, `.github/workflows/checks.yml:30-31`, `scripts/check_reviews.py:17-19` and the description's "Still open" section now say a pull request is judged by its own copy. Round 1 named accurate wording as one of the two ways to resolve this, and asked for it in five places. Four changed. The fifth, `README.md:88`, is Nit 3 below. It no longer blocks because that row lost its false fork claim and points to step 6, and the limit is now stated next to the code it describes and in the folder's own README.
2. **The text named a fork's `main` as covered.** Resolved. `scripts/check_reviews.py:12-13` no longer names forks. `reviews/README.md:3` and `.github/workflows/checks.yml:29-30` say a fork's pull request gets a read-only token, the run fails and no status lands. `README.md:88` and `reviews/README.md:3` now scope the hold to a branch in this repo. The stand-in run with the post refused still exits 1 with no status.

## Nit

1. **The new folder test passes when it can't see the base.** `scripts/check_reviews.py:60`. With `reviews/` deleted and `GITHUB_BASE_REF` empty, or with `origin/<base>` not fetched, the step posted `success` with "reviews: ok, nothing to review (no out/ or reviews/ folder)". `git` returns nothing both when the base has no `reviews/` and when the ref can't be read, and the line treats the two alike. On a real runner neither happens today: GitHub sets the variable on every pull request, and the log of run 46531575452 shows `fetch-depth: 0` bringing in `origin/main`. A copy that changes the checkout to a shallow or single-branch fetch reopens the hole without a sign.
2. **The self-edit limit leans on a review that such a pull request doesn't need.** `scripts/check_reviews.py:17-19`, `reviews/README.md:3` and `.github/workflows/checks.yml:30-31` say the pull request's review reads any change to the script or the workflow first. A pull request that rewrites the script reaches `success` with no review file at all, so the hold is the owner reading that diff before the merge (`AGENTS.md:52`). The instruction to read those changes first also sits in three files the reviewer is not told to open. `.claude/agents/reviewer.md:9` sends it to `AGENTS.md` and `REVIEW.md`, and neither carries the line. One line in `REVIEW.md` would put it where it gets read.
3. **`README.md:88` still reads as unqualified.** It says the script holds every pull request from a branch in this repo. The fork half of that sentence is now right. The self-edit limit is in the three places above and not here. A pointer to `reviews/README.md` would do.

## Round 1 nits and notes

- Nit 1 (a push run and a pull request run on one commit) was not part of this commit and stays open.
- Nit 2 (force-push wording) is fixed at `reviews/README.md:3`, which now says the commit is "no longer in the repository" and that a force-push "usually" leaves that. `README.md:88` and `.github/workflows/checks.yml:25-26` keep the earlier wording.
- Nit 3 (what a push reports) is fixed. `reviews/README.md:3` says a push to main reads no branch review and posts success that says so, and scopes the "success comes only" sentence.
- Nit 4 (description). The new-script table now gives its command. The "starter's copies" sentence and the "Also in this repo" heading remain.
- Pre-existing 2 (status source) is taken up at `README.md:51`, `SETUP.md:36`, `reviews/README.md:3` and `.github/workflows/checks.yml:32-33`, which now say to require `review` from GitHub Actions. Main here is set that way.

## What held

- **The description's thirteen rows reproduce.** Head `main`, `master`, `HEAD` and `feature-x` with no review post `pending`. An empty head name posts `failure`. A push to main posts `success` with "reviews: ok, no branch review read (only pull requests need one)". A ready review posts `success` with "reviews: ok, Fable review ready for" the head commit, and a stale one posts `pending`. Deleting `reviews/` and swapping it for a file post `failure`. A push with no `reviews/` posts `success` with "reviews: ok, nothing to review (no out/ or reviews/ folder)". Run locally, `feature-x` exits 1 with the "missing" line and `main` exits 0.
- **Paths this commit didn't touch still behave as in round 1.** A changes-needed review and a `Reviewed:` commit missing from the checkout post `failure`. A push with `out/` and `reviews/` posts `success` with both parts in the description, 100 characters, under the 140 that `.github/workflows/checks.yml:46` keeps.
- **Pushes to main keep working.** The folder test at `scripts/check_reviews.py:58-60` runs only on a pull request, so a push that removes `reviews/` still exits 0.
- **A base without `reviews/` stays opted out.** With `GITHUB_BASE_REF` pointed at a ref whose tree is empty, a merge checkout with no `reviews/` posted `success` with "nothing to review". A real pull request into such a base was not built. By a read of `scripts/check_reviews.py:60` it gives the same, which is the folder switch working as `reviews/README.md:5` describes.
- **The brief check passes.** `AGENTS.md: ok (5,375 of 16,000 characters, 5 of 5 headings)` and eight examples ok.
- **Nothing private** in the fix commit or the description. No em dash and no semicolon in the added prose.

## Limits

- The fix commit is local. The pull request's head on GitHub is still `dacefbd`, so no real runner has run the new script. The first run after the push will show the "reviews: ok, " description.
- The folder test's `failure` has not run on a real runner. It rests on the local runs plus the fetch line in the log of run 46531575452.
- The fork behaviour still rests on GitHub's documentation and a stand-in run.
- The description's Vale result was not re-run, since the style is not in this repository.
