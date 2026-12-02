Verdict: ready
Reviewed: 6846a6e59a9d198229792e69d4c6ad9316ec9093

Round 1, December 2, 2026. Reviewed `git diff origin/main...HEAD` (one commit, four files, 24 lines added and 11 removed) and the description of pull request 12. The diff touches `scripts/`, `.github/` and the reviewer file, so I read those first.

No Important findings. One nit, in two parts, and two pre-existing notes. Neither change to the script opens a route to success: the stale check got stricter, and both arms of the new merge-base test still add a problem and exit 1.

## The first live run of the `environment:` line

Run 46988203032 is this pull request's own `review` run, on `pull_request_target`, from main's copy at `dda1074`. Read through the API and the run log on December 2, 2026.

- **The job was let into the environment.** `review-gate` allows only the branch `main` (one branch policy, read from the API), and the `review-gate` job ran to success. Its deployment went waiting, queued, in progress, success.
- **It posted through the GitHub Actions path.** The variable is unset, so the check step and the token step were skipped. The head commit has one status, `review`, pending, "Waiting for a Fable review of 6846a6e", from `github-actions[bot]`.
- **The token had the three permissions the job asks for:** Actions read, Contents read, Statuses write.
- **The run steps use `bash -e {0}`.** That confirms the shell I had only assumed in round 2 of the pull request 11 review.
- **The deployment record sits on the pull request, not on main.** Deployment 8240638438 has ref `review-gate-cleanup` and sha `6846a6e`, the head commit. In the pull request 11 review I reasoned it would land on main's latest commit. That was wrong. I expect every pull request to carry a `review-gate` deployment on its own head commit from now on, which is reasoned from this one run.

What the run settles: a `pull_request_target` job is admitted by a `main`-only policy, which was unverified in both rounds on pull request 11. What it leaves open: that a branch's own workflow is refused. The record's ref is the pull request's branch while the policy allows only `main`, so the record alone can't show which ref GitHub judged. The refusal test planned in pull request 11 (a branch workflow that names `review-gate` on `push` and on `pull_request`) needs neither the App nor a key, so it can run before the key is stored, and it should.

## Nits

1. **`reviews/README.md:3` still describes the old rule.** It says the script holds a pull request until "nothing outside this folder has changed since that commit." After this change a path inside the folder counts too, unless it is the branch's own review file. The same paragraph says a pull request that deletes the folder fails, with no word on a branch cut before main had it. The script's docstring was updated (`scripts/check_reviews.py:11-16`) and this file was not. The new text also describes the old-branch wait more strictly than the code holds it. The docstring (`scripts/check_reviews.py:15-16`) says such a branch waits for main to be merged into it, and the message (`scripts/check_reviews.py:79`) says to merge main and then run the reviewer. A review file committed alone creates `reviews/` and clears the wait, as it did before this change, so the merge is advice.

## Pre-existing

- **A branch whose name has a non-ASCII character or a double quote can never reach success (`scripts/check_reviews.py:105`, `scripts/check_reviews.py:111`).** `git diff --name-only` prints such a path quoted and escaped, so the branch's own review file never equals `reviews/<branch>.md` and is reported as changed. Branches named `fix-é` and `dq"name` with a ready review stay pending under this script, and `fix-é` does under main's current one too. It fails closed. Run by hand on those two branches, `git diff --name-only -z` prints both paths plain. `-c core.quotePath=false` fixes `fix-é` and still quotes the double-quote name, so `-z` with a split on the NUL byte is the fix.
- **Each run leaves a deployment on the pull request's head commit** (above). It comes from the `environment:` line merged in pull request 11, and `deployment: false` is the documented way to stop it, still not run here.

## What I was asked to judge

**Can the merge-base path turn a real deletion into pending, or be fooled?**

I ran main's patched script (`gate` at `6846a6e`) against a separate full clone, with the variables `pull_request_target` sets, and mapped the exit code and output to a state with the workflow's own test from `review.yml:75-83`.

| Branch | Output | State |
| --- | --- | --- |
| cut before main had `reviews/`, one commit of work | `reviews/old-work.md: missing. This branch was cut before main had reviews/ ...` | pending |
| cut from current main, deletes `reviews/` | `reviews/ is gone on this pull request, but main has it ...` | failure |
| old branch that merged current main, then deletes `reviews/` | the same | failure |
| current branch that deletes `reviews/`, then merges an old side branch | the same | failure |
| cut from `94b6dc1`, deletes `reviews/`, merges a commit main also holds that lacks it (two merge bases, one with the folder and one without) | the same | failure |
| unrelated history, no `reviews/` | the same | failure |
| `reviews/` swapped for a file | the same | failure |
| old branch, `GITHUB_HEAD_REF` empty | the same | failure |
| old branch, checkout of depth 1 (main's commit absent) | the same | failure |
| built by hand on a pre-`reviews/` commit, carrying the current tree without `reviews/` | `reviews/old-lookalike.md: missing ...` | pending |

- **A real deletion on a branch that holds any main commit with the folder stays failure.** The merge base is then a commit that has it. Merging an old commit in doesn't move the merge base back.
- **A deletion can be dressed as an old branch,** by rebuilding the work on a commit from before the folder existed (last row). Git can't tell that from a branch that is really old, and nothing is gained: the state is pending, the run exits 1, and the way forward is the same merge of main, which brings the folder back.
- **With two merge bases git names one.** In the case I built it named the one with the folder. If it named the other, the result would be pending in place of failure, never success.
- **A shallow or missing main commit fails closed.** `git merge-base` errors, the script takes the deletion message, and the state is failure. In the workflow the pull request's checkout uses `fetch-depth: 0` (`review.yml:59`), and the live run's log shows it fetching every branch and tag. Main's own checkout is depth 1, which is enough for the script to read main's commit id from it.
- **Branch names.** Old branches named `old#we+ird&x`, `old-é`, `old'q` and `old"dq` all come out pending with the name printed as given, and branches named `del#we+ird&x`, `del-é` and `del"dq` that delete the folder all come out failure. The new message is the only new use of the name. Git refuses a space or a colon in a ref name (`git check-ref-format` rejects both), so a name can't forge the `: missing. ` or `changed since. Re-run the reviewer.` text the workflow reads as pending. The output is still printed inside the stopped-commands block.

**Does narrowing the exemption break the normal flow?**

Run with the same harness on a branch cut from `6846a6e`:

| Step | State |
| --- | --- |
| no review yet | pending |
| round 1 review committed, changes needed | failure |
| fix pushed, old review still there | failure |
| round 2 review rewritten to ready and committed | success |
| work committed after the ready review | pending |
| `reviews/README.md` edited after | pending |
| another branch's review file added after | pending |
| `out/reviews/doc.md` added after | success |
| `out/doc.md` added after | pending |
| branch `feature/slash`, ready review at `reviews/feature/slash.md` | success |
| the same, then `reviews/feature/other.md` added | pending |
| branches named `we#ird+name&x` and `quote'd`, ready review | success |

The reviewer's own file can be written and rewritten across rounds, and reviews under `out/reviews/` can still change after the branch review. The description's five evidence lines match what I got, apart from the short hashes, which belong to its own test commits.

**Is anything stale?** `reviews/README.md:3` (the nit). I searched the Markdown, the workflow and the script for the old wording and found no other place. `README.md:88` now says pull requests into main, which matches `review.yml:38-41`. The reviewer file's last sentence reads cleanly at `.claude/agents/reviewer.md:9` and means what it meant before.

**The `review.yml` change.** Comment text at `review.yml:20-22` and one message at `review.yml:94`. The file still parses as YAML with six steps. The message is plain text inside a double-quoted `echo` and adds no expansion. Both of round 2's nits from pull request 11 are closed by this diff.

**Privacy.** The diff, the commit message and the description name no private repo, client, local path or personal email. The author and committer match main's history. The pull request has no comments.

**The checks.** `python3 -P scripts/check_brief.py` prints `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`. The pull request's `check` run passed (run 46988202982).

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P scripts/check_reviews.py
reviews: ok, Fable review ready for 6846a6e
$ echo $?
0
```
