Verdict: ready
Reviewed: fb71d37d1607d18ca489ef32d92fe2691ae68e63

## Round 2, December 2, 2026 (confirm only)

Round 1 reviewed `271f0a0` and said ready. Two commits followed. `56cd713` changes one sentence in `reviews/README.md`, in answer to round 1's nit 1. `fb71d37` adds round 1's review file, byte for byte as written. `git diff 271f0a0 fb71d37` touches those two files and nothing else. This round covers the sentence, the exemption that let it through, and the live success run.

No Important findings. One nit and one pre-existing note.

**The sentence, `reviews/README.md:3`.** It now reads: "A pull request from a fork gets no status, so it can't merge into main. One into another branch gets no status either, and nothing there requires one."

- The second sentence is right. Branch protection is on main only (read live in round 1), so a pull request into another branch is outside the check, and the file no longer says its merge is blocked.
- The first sentence is right for a fork's pull request that leaves `.github/` alone: no status, and main requires one.
- **Nit.** "So it can't merge into main" is stated flat, and it is the claim round 1 of the pull request 8 review asked to have taken out of `review.yml`. A fork's own workflow can't post a status, but it can run a job named `review`, which is a check run from GitHub Actions with that name. Where no `review` status exists, that check run may satisfy the required name by itself. Not tried live. The next sentence in the file covers a workflow that posts `review`, and not this route, which `review.yml:15-17` and `.claude/agents/reviewer.md:9` do name. "So nothing from this check lets it merge into main" would be exact.

**The exemption that let the sentence through, `scripts/check_reviews.py:99`. Pre-existing, not Important.**

- The stale check ignores every path that starts with `reviews/` or `out/reviews/`. That covers `reviews/README.md`, other branches' review files and anything else put in the folder, not only this branch's review file. So a doc edit there after the reviewed commit passes with no re-review. The live run below shows it: the review named `271f0a0`, the head was `fb71d37`, `reviews/README.md` had changed in between, and main's gate printed `reviews: ok`.
- I rate it Pre-existing for three reasons. The line is unchanged by this pull request and has been on main since the gate was written. Nothing under `reviews/` is run or read by a check, so what gets through is prose. And it gives a writer no power the folder doesn't already give: the review file itself has to be exempt, and whoever can edit `reviews/README.md` unreviewed can edit a verdict line the same way. The gate holds work to a review. It can't tell who wrote the review.
- It is still worth narrowing, in a pull request of its own: exempt only `reviews/<branch>.md` and `out/reviews/`, so an edit to `reviews/README.md` or to another branch's review record counts as a change. One case to watch for until then: a reviewed file that points into `reviews/` (a symlink or an include) could have its content changed afterwards without going stale. The pointer itself would show in the diff the reviewer reads.
- For this pull request the gap is closed by this round, which read the sentence at `fb71d37`.

**The live success run. Run 46974628881, workflow `review`, event `pull_request_target`, pull request 9 into main, attempt 1, concluded success.** Read with `gh run view --log` and the statuses API.

- The gate checkout is main: `git log -1` prints `dcfb0eca79f119755cdaac28848f30d1b1b68d69`.
- The `pr` checkout is `ref: fb71d37d1607d18ca489ef32d92fe2691ae68e63`, fetched with `+refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/*`.
- The gate step's output, in full:
  ```
  ::stop-commands::***
  reviews: ok, Fable review ready for fb71d37
  ::***::
  ```
- The post step's environment is `SHA: fb71d37d1607d18ca489ef32d92fe2691ae68e63`, `STATE: success`, `DESC: reviews: ok, Fable review ready for fb71d37`. It prints `review status on fb71d37d1607d18ca489ef32d92fe2691ae68e63: success`.
- The commit's one status: `review`, state `success`, description "reviews: ok, Fable review ready for fb71d37", created 21:28:16 UTC by `github-actions[bot]`, linking to run 46974628881.
- Its check runs are `check` (success, run 46974639787) and `review-gate` (success). GitHub reports the pull request as mergeable with a clean merge state.
- `56cd713` has no status and no runs. It was pushed together with `fb71d37`, and only the head gets a run.

With this, both `pending` and `success` from `review.yml` have run on a runner, each from main's copy of the script. `failure` has not. The `edited` filter is still unexercised, since it is not on main yet.

Round 1's nit 1 is fixed for `reviews/README.md`. `README.md:88`, `AGENTS.md:33` and `docs/start-without-git.md:19` are as they were. Nits 2 to 4 stand as written.

## Round 1, December 2, 2026

Round 1 reviewed `271f0a0f2446a2caf7fbd9aa431033ffd9257f0f`. This round covers the one commit on the branch against main (`dcfb0ec`): `.github/workflows/checks.yml` (37 lines removed), `.github/workflows/review.yml` (4 added, 3 removed), `scripts/check_reviews.py` (9 added, 7 removed), and one line each in `reviews/README.md` and `.claude/agents/reviewer.md`. Read with `AGENTS.md`, `REVIEW.md` and the description of pull request 9. The changes under `.github/`, `scripts/` and the reviewer file were read first.

No Important findings. The diff removes a poster of the `review` status and narrows when the remaining one re-runs. I found no change that lets `review` reach success without a ready review. Four nits and one pre-existing note follow.

## The live runs the description points to

Read on December 2, 2026 with `gh run view --log` and the statuses and check-runs API. This pull request is the first time `review.yml` has run on a runner.

**Run 46973022780, workflow `review`, event `pull_request_target`, pull request 9 into main, attempt 1, concluded success.**

- Token permissions in the log: Contents read, Metadata read, Statuses write.
- The gate checkout is main: `fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +dcfb0eca79f119755cdaac28848f30d1b1b68d69:refs/remotes/origin/main`, then `git log -1` prints `dcfb0eca79f119755cdaac28848f30d1b1b68d69`. So the script that ran is main's, not this branch's.
- The `pr` checkout is the head, with full history: `ref: 271f0a0f2446a2caf7fbd9aa431033ffd9257f0f`, `fetch-depth: 0`, `persist-credentials: false`, `lfs: false`, and `fetch --prune --no-recurse-submodules origin +refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/*`. `HEAD is now at 271f0a0`. Both checkouts remove the auth header from git config before the next step.
- The gate step's environment is `REVIEW_ROOT: pr` and `PR_HEAD_SHA: 271f0a0f2446a2caf7fbd9aa431033ffd9257f0f`, and nothing else. Its output, in full:
  ```
  ::stop-commands::***
  reviews/review-from-main-step-two.md: missing. Commit the work, then run the reviewer subagent on this branch.
  ::***::
  ```
- The post step's environment is `GH_TOKEN: ***`, `SHA: 271f0a0f2446a2caf7fbd9aa431033ffd9257f0f`, `STATE: pending`, `DESC: Waiting for a Fable review of 271f0a0`. It prints `review status on 271f0a0f2446a2caf7fbd9aa431033ffd9257f0f: pending`.

**Run 46973021816, workflow `checks`, event `pull_request`, concluded success.** This is the pull request's own copy of `checks.yml`.

- Token permissions in the log: Contents read, Metadata read. No Statuses line.
- Checkout is `fetch-depth: 1` of the merge commit.
- The steps are checkout, setup-python and "Check the brief". The brief check prints nine `ok` lines, starting `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`. No step runs `check_reviews.py` or posts a status.

**Statuses and check runs on `271f0a0`.**

- One status in the commit's whole history: `review`, state `pending`, description "Waiting for a Fable review of 271f0a0", created 21:19:17 UTC by `github-actions[bot]`, linking to run 46973022780.
- Two check runs, both from GitHub Actions: `review-gate` (success) and `check` (success). Neither is named `review`.
- Branch protection on main still requires `check` and `review`, each pinned to app 15368, and applies to administrators.

**What the live runs settle, and what they don't.**

- Two things the review of pull request 8 judged by reading are now seen on a runner: the refspecs `actions/checkout` uses for a bare sha, and the stop markers around the script's output.
- No command line sat inside the stopped block, so "the runner ignores commands there" still rests on GitHub's docs.
- Only `pending` has run on a runner. `success` from `review.yml` will first happen on the commit that adds this file, so this file can't record it. Whoever commits it should confirm the status flips and name that run in the pull request.
- The run used main's `review.yml`, which does not have the `edited` filter yet. The filter is unexercised until this merges.

## The `edited` filter

`review.yml:28` adds `(github.event.action != 'edited' || github.event.changes.base)`.

- GitHub's webhook page for `pull_request` (read December 2, 2026) says `edited` fires when "the title or body of a pull request was edited, or the base branch of a pull request was changed", and marks `changes` as required. That page does not spell out what is inside `changes`.
- The shape comes from the published webhook schema in `octokit/webhooks` (`payload-schemas/api.github.com/pull_request/edited.schema.json`, read the same day): `changes` may hold `title`, `body` and `base`, each optional, and `base` holds `ref.from` and `sha.from`. So `changes.base` is an object on a retarget and absent on a title or description edit.
- GitHub's expressions page lists the falsy values as `false`, `0`, `-0`, `""`, `''` and `null`, so an object is truthy. Its contexts page says a property that does not exist evaluates to an empty string, so the absent case is falsy and does not error.
- If any of that were wrong, a retarget would not re-run and no status would post, which holds the merge. A skipped run can't leave a stale pass either. A status belongs to a commit, and among the edits to a pull request only a base change alters the result for the same commit.
- The YAML parses to the three-part `if` as written.

## Nits

1. **Four doc lines are still short of the code.** `reviews/README.md:3` says a pull request from a fork "or one into another branch, gets no status, and the merge stays blocked". Nothing blocks a merge into another branch, since only main requires `review`. That pull request is outside the check, and the work is judged when its branch goes into main. `README.md:88` says the script holds "every pull request from a branch in this repo", `AGENTS.md:33` says "the same check runs on every pull request", and `docs/start-without-git.md:19` says it "holds any work without a ready review". All three now mean pull requests into main. `AGENTS.md` needs the owner's go-ahead to change.
2. **A push to main no longer runs `check_reviews.py` at all, and "What was deleted" does not say so.** Before, an `out/` file pushed straight to main with no review failed the run on main. Now nothing runs. Nothing posts success either, and a protected main takes no direct push, so this is a lost warning for unprotected copies and not a way through the gate. It leaves three parts of the script that no workflow here reaches: the git lookup at `scripts/check_reviews.py:68-69`, the push case at `:75` and the "no branch review read" line at `:104-105`. The sandbox still gets `reviews: ok, no branch review read (only pull requests need one)` from that path. They could go, or the docstring could say they serve a run by hand.
3. **`scripts/check_reviews.py:66` hard-codes "main" in the message.** The workflow compares with `github.event.repository.default_branch` (`review.yml:27`). A copy of the starter whose default branch has another name gets a message naming a branch it doesn't have. The docs say main throughout, so this is a wording gap only.
4. **The description's Evidence section holds no command or output, and "makes it the only poster" is stated flat.** `.github/pull_request_template.md` asks for the commands and output in the description. It points here instead, and the section above carries them. On "only poster": four remote branches still carry the old step in their own `checks.yml` (`projects-plans-and-local-threads`, `review-from-main`, `review-gate-any-branch`, `reviewer-reads-gate-first`), and so does every commit of main before this merge. See the pre-existing note.

## Pre-existing

- **The old posting step lives on in history (`.github/workflows/checks.yml` at any commit before this merge).** A `pull_request` run uses the workflow from the merge of head into base. A head and a base both cut from commits before step two would still run the old step and post `review` on the head commit, and a three-dot diff of that head against main would show no change under `.github/`. This is the "workflow on any pushed branch" route the docs now name, and only a status source a branch can't use closes it. Reasoned, not run. A branch cut from main after this merge, or merged with it, gets main's `checks.yml` and posts nothing.

## What I was asked to judge

- **Does anything still claim a pull request is judged by its own copy?** Not in the live docs or code. A search for "own copy", "own version", `checks.yml` and "push to main" across the Markdown, Python and workflow files finds the claim only in four dated review files under `reviews/` (`review-from-main.md`, `review-gate-any-branch.md`, `review-status-waits.md`, `reviewer-reads-gate-first.md`). Those are records of what was true when written and should stay as they are. `.claude/agents/reviewer.md:9` now says the opposite, correctly, and keeps the one own-copy fact that is still true: the reviewer and review instructions are read from the pull request's copy.
- **Do the docs match the code?** The script docstring, `reviews/README.md`, `.claude/agents/reviewer.md` and the header of `review.yml` describe main's copy judging the pull request, the default-branch and same-repo limits, and what the check can't stop. The gaps are nit 1.
- **Does removing the old step open anything?** No. `checks.yml:11-12` drops `statuses: write`, so the job that runs on the pull request's own code can no longer post a status with its token. The full-history fetch went with it, and the brief check needs none (live run above).
- **Does the reviewer file change weaken the review?** No. The rule that a route to success without a ready review is Important is unchanged, and the new sentence names the job-named-`review` route.
- **Anything private?** No private repo name, client name, local path or personal email in the diff, the description or the commit. The commit uses the GitHub noreply address. No em dash in the added lines.

## Local runs

A throwaway sandbox, as in the review of pull request 8: a bare copy of the repo as the remote, a `pr` checkout built with the refspecs seen in the live log, and the gate run as `python3 -I gate/scripts/check_reviews.py` with `REVIEW_ROOT=pr` and the `pull_request_target` variables. Each case ran twice, once with main's script (`dcfb0ec`, what the live workflow runs today) and once with this branch's (`271f0a0`, main after the merge). States come from the classifier at `review.yml:60-67` with the system grep. macOS, BSD grep, Python 3.15.2.

| Case | Output | Exit | State |
| --- | --- | --- | --- |
| No review file | `reviews/t-work.md: missing.` | 1 | pending |
| Ready review naming the reviewed commit | `reviews: ok, Fable review ready for <head>` | 0 | success |
| Review says changes needed | `not 'Verdict: ready'` | 1 | failure |
| `checks.yml` edited after the review | `reviewed a40a113, but .github/workflows/checks.yml changed since` | 1 | pending |
| `reviews/` deleted, base main | `reviews/ is gone on this pull request, but main has it` | 1 | failure |
| Same head, `GITHUB_BASE_REF` names another branch | with main's script "but nobase has it", with this branch's "but main has it" | 1 | failure |

The two scripts differ only in the last row's message, which is the change at `check_reviews.py:66`.

`python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/` prints nine `ok` lines locally, exit 0, the same nine as the live run.

## The check on this branch

Run after this file was written, before it was committed:

Round 1, at `271f0a0`:

```
$ python3 -P scripts/check_reviews.py
reviews: ok, Fable review ready for 271f0a0
$ echo $?
0
```

Round 2, at `fb71d37`, after this file was updated:

```
$ python3 -P scripts/check_reviews.py
reviews: ok, Fable review ready for fb71d37
$ echo $?
0
```
