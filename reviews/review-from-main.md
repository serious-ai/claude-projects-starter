Verdict: ready
Reviewed: 07ad750bd4616b80044cd0ea45d1551021a281a1

Round 2, December 2, 2026. Round 1 reviewed `4165ade` and said changes needed, with one Important finding. This round covers what changed since: the fix commit `00a7445` (`.github/workflows/review.yml`, 18 lines added and 11 removed, and `scripts/check_reviews.py`, 8 added and 2 removed) and the updated description of pull request 8. The third commit, `07ad750`, adds only round 1's review file. I also re-read the whole diff against main (`review.yml` 79 lines, `check_reviews.py` 12 added and 4 removed) and re-ran these sandbox routes on the new head: 1 to 4, A, 5, 5c, G, H and I from round 1, a new 5d, and four runs of the script judging its own checkout. Round 1's runs B to F were not re-run, because the fix commit leaves `first_lines` and the stale-diff code as they were.

No Important findings. Round 1's Important finding is closed in main's copy of the gate. Three nits and one pre-existing note follow.

## Round 1 findings, one by one

- **Important 1, closed.** `scripts/check_reviews.py:63-65` now compares a pull request that has no `reviews/` with the gate's own checkout whenever `REVIEW_ROOT` points somewhere else. No git lookup is left in that path, so there is nothing for a base branch or a tag to fool. Routes G, H and I, which each posted `success` in round 1, now exit 1 with state `failure` (table below). `review.yml:25-27` skips the job unless the base is the default branch, and `review.yml:21` adds `edited`, so retargeting a pull request to main runs the gate again. The path where the script judges its own checkout now spells the ref in full at `check_reviews.py:67`, and the tag no longer fools that one either (run H-own).
- **Nit 1, fixed.** `review.yml:7-9` no longer says a fork's pull request can't merge. `review.yml:15-17` and the description now name a workflow on any pushed branch and a job named `review`.
- **Nit 2, fixed.** `review.yml:4-5` and the description say default branch.
- **Nit 3, fixed.** `review.yml:55-58` prints the script's output between `::stop-commands::` and a 32-character random token made after the output was captured, so the pull request can't know it. Run A shows the file name's `::notice::` line landing inside the stopped block. That the runner ignores commands inside the block is from GitHub's workflow commands page, not from a run. The wrap covers standard output only. Python's error output prints earlier, at `review.yml:52`, outside the block. I read every place the script can raise (a review file that is not UTF-8, a file name that can't be encoded for printing) and none puts text the pull request chose at the start of a line: git's own errors are captured at `check_reviews.py:39`, and Python reports the byte and its position, not the content. So the description's claim that the step's log output can't issue workflow commands holds as far as I can read it. If `openssl` were missing, the step would fail and no status would post, which is the safe direction.
- **Nit 4, fixed.** The description's Evidence section carries the command and each output.
- **Nit 5, deferred to step two** as the description says. Not repeated here.

## Nits

1. **`review.yml:21`: `edited` also fires when a pull request's title or description changes.** Each edit of the description re-runs the gate and posts the same status again. While the review says changes needed, each of those runs fails and sends another failure email. Adding `github.event.action != 'edited' || github.event.changes.base` to the `if` at `review.yml:25-27` would keep only the retarget. The repeat is harmless to the gate.
2. **The description says "A run outside CI now spells the ref in full."** The full ref at `check_reviews.py:67` is used when the script judges its own checkout in CI, which is the old step in `checks.yml`. Outside CI the dropped-folder check never runs, because `check_reviews.py:68` needs a pull request event.
3. **`check_reviews.py:69` names `GITHUB_BASE_REF` in the message when the comparison was with the gate's own checkout.** Through the workflow the two are the same, since the job runs only for the default branch. Run by hand with another base, the message blames a branch that was never read (runs G and I print "but nobase has it" and "but no-such-branch has it").

## Pre-existing

- **Until step two, the old step still posts base-relative results (`.github/workflows/checks.yml:23-56`, `scripts/check_reviews.py:67`).** A pull request into a branch without `reviews/` runs its own copy of `checks.yml` on `pull_request`, and that copy posts `success` on the head commit (run G-own). A status belongs to the commit. If the same head also has a pull request into main, the status that lands last should be the one that counts, since GitHub reads the newest status for each name. Not tried live. Main's new job closes its own side of this and can't close the old step's side, because the old step is the pull request's copy. Removing the step in step two closes it for unedited branches. Main has this same exposure today, so merging step one adds nothing to it. The same path still reads a base that does not resolve as "no reviews folder" (run I-own). A real pull request's base always resolves, so I found no way to reach that one.

## What I was asked to judge, again

- **pull_request_target safety.** Unchanged from round 1 and still sound. Expressions appear only in `with` and `env` (`review.yml:42`, `49`, `71-74`). The new `if` reads the event payload and is not a script. The gate step has no token and runs main's copy with `python3 -I`. Nothing from the pull request is executed.
- **The script under the new event.** Runs 1 to 5d behave as in round 1. The dropped-folder check no longer depends on what the pull request's checkout can resolve.
- **Can the job name satisfy `review`?** No, as in round 1. The job is still `review-gate` (`review.yml:24`). A skipped job on a fork or on another base is a skipped `review-gate`.
- **Are the description's claims accurate?** Yes, apart from nit 2. The three dropped-folder results in its Evidence reproduce (runs 5, G and H). "Nothing deleted" holds: the removed lines are replaced in place.
- **Anything private?** No private repo name, client name, local path or personal email in the diff, the description or the three commits. All three commits use the GitHub noreply address. No em dash in the added lines.

## How this was checked

Same sandbox as round 1, rebuilt on the new head: a bare copy of the repo as the remote with its `main` set to this branch's head, a `gate` checkout of that head, and a `pr` checkout built with the refspecs `actions/checkout` uses for a sha with full history. The gate ran as `python3 -I gate/scripts/check_reviews.py` with `REVIEW_ROOT=pr` and the `pull_request_target` variables. The "own" runs ran the head's script from the pull request's checkout with the `pull_request` event and no `REVIEW_ROOT`, as the old step does. States come from the classifier at `review.yml:59-66` with the system grep. macOS, BSD grep, Python 3.15.2.

`review.yml` has still never run on a runner and can't until it is on main. Its YAML parses, with the four event types and the two-part `if` as written. That the base-branch skip and the `edited` re-run behave on GitHub as documented is by reading only.

| Run | Case | Output | Exit | State |
| --- | --- | --- | --- | --- |
| 1 | No review file | `reviews/t-work.md: missing.` | 1 | pending |
| 2 | Ready review naming the reviewed commit | `reviews: ok, Fable review ready for b5e9412` | 0 | success |
| 3 | Gate edited and `scripts/subprocess.py` planted after the review | `reviewed d4d6535, but scripts/check_reviews.py, scripts/subprocess.py changed since` | 1 | pending |
| 4 | Review file is a symlink to a ready file outside the checkout | `not 'Verdict: ready'` | 1 | failure |
| A | `out/` file name with a newline and a workflow command | four lines inside the stopped block | 1 | failure |
| 5 | `reviews/` deleted, base main | `reviews/ is gone on this pull request, but main has it` | 1 | failure |
| 5c | `reviews/` replaced by a file | same as 5 | 1 | failure |
| 5d | `reviews` is a symlink to an empty folder inside the checkout | `reviews/t-work.md: missing.` | 1 | pending |
| G | `reviews/` deleted, base is a branch without `reviews/` (the job would skip this, script run anyway) | `reviews/ is gone on this pull request, but nobase has it` | 1 | failure |
| H | `reviews/` deleted, base main, tag `origin/main` on a commit without `reviews/` | same as 5 | 1 | failure |
| I | `reviews/` deleted, base names no branch | `reviews/ is gone on this pull request, but no-such-branch has it` | 1 | failure |
| H-own | H, the script judging its own checkout | same as 5 | 1 | failure |
| 5-own | 5, the script judging its own checkout | same as 5 | 1 | failure |
| G-own | G, the script judging its own checkout | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | success |
| I-own | I, the script judging its own checkout | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | success |

`python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/` prints nine `ok` lines, starting `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`, exit 0.

Live, read only: the head commit's `review` status is `failure` and its `check` run failed. Both come from the old step reading round 1's "changes needed", which is what that step should do.

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P scripts/check_reviews.py
reviews: ok, Fable review ready for 07ad750
$ echo $?
0
```
