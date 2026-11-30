Verdict: ready
Reviewed: 5ece3b530e9cc826ecd3446c20406d924b55c042

# Review of `fable-reviewer-subagent`

Round 2. Covers only the fix commit, `git diff bdd8934 5ece3b5` (four files). Round 1 reviewed bdd8934 and posted three Important findings and five Nits. No pull request exists for the branch yet, so there was no pasted evidence to compare against. Each result marked "Verified" was run in a throwaway clone of this repo at 5ece3b5, with GitHub runs simulated by setting the same environment variables and checking out a merge commit. Anything else is a read of the file cited.

## Important

None. The three round-1 findings are fixed:

1. Two `check` runs per pull request commit. `.github/workflows/checks.yml:4-5` now limits the push trigger to main, so a pull request commit gets one `check`, from the pull_request run. This is a read of the parsed workflow (`push: branches: [main]`, `pull_request`), not a run on GitHub, since the branch has no pull request yet. `README.md:52` and the docstring at `scripts/check_reviews.py:12-13` now match the workflow.

2. A ref name on the `Reviewed:` line. `scripts/check_reviews.py:63` now requires 40 lowercase hex characters. Verified: `HEAD`, the branch name, a 7-character sha, an uppercase sha, a sha with trailing text and an empty value each exit 1 with `needs a 'Reviewed: <full 40-character sha>' line`. `Reviewed: HEAD` also fails in the simulated pull request checkout where it passed in round 1. A full sha still passes, and a work commit after it still fails with `changed since`.

3. The two shapes conflicting. `scripts/check_reviews.py:70` now exempts `out/reviews/` as well as `reviews/`. Verified: a branch whose `out/reviews/report.md` and `reviews/<branch>.md` are committed together after the reviewed commit exits 0. Editing `out/report.md` after that exits 1 with `out/report.md changed since`.

## Nit

1. `.github/workflows/checks.yml:5` against `scripts/check_reviews.py:53`. The script treats `master` as a trunk name, but the push trigger names only `main`. A project whose default branch is `master` gets no check on its default branch after a merge. Pull requests are still checked.

Two of the four places in round 1's fail-open Nit are also fixed and verified: a rename into `reviews/` now reports the deleted path as changed (`--no-renames`, line 66), and a failed diff now exits 1 with `couldn't diff` (lines 67-69). The other round-1 Nits were not part of this commit and stay open: a pull request from a head branch named `main` or `master` is skipped, local runs ignore uncommitted edits, the `out/` shape has no staleness check and covers only top-level `.md` files, the three-round cap has no counter, `AGENTS.md:63` has no check behind it, and review files left on main get copied into every project made from the template.

## Pre-existing

None.

## Checked and found fine

- `python3 scripts/check_brief.py AGENTS.md examples/*.md`: exit 0, all nine files ok (`AGENTS.md: ok (5,058 of 16,000 characters, 5 of 5 headings)`, eight examples ok).
- Pull request simulation with the merge commit checked out and `PR_HEAD_SHA` set: a reviewed branch passes after main moves on, and a work commit after the reviewed commit exits 1 (`reviewed <sha>, but a.txt changed since`). This closes the gap noted in round 1, where the stale case had only been run locally.
- A slash branch (`claude/fix-thing`, review at `reviews/claude/fix-thing.md`) passes. A shallow clone fails closed. Main and a detached checkout are skipped locally, as before.
- `.claude/agents/reviewer.md:14` now tells the reviewer to write the full 40-character sha, which matches what line 63 of the script accepts.
- Private content: the fix commit adds no client names, personal emails, internal paths or private links.
