Verdict: changes needed
Reviewed: 4165adefb78e83ad2dc78f46f6496d74e864cc9a

Round 1, December 2, 2026. This round covers the one commit on the branch against main: a new `.github/workflows/review.yml` (72 lines) and `scripts/check_reviews.py` (5 lines added, 3 removed). Read with `AGENTS.md`, `REVIEW.md` and the description of pull request 8.

One Important finding, five nits and two pre-existing notes. The workflow itself is built safely. No pull request content is run, nothing from the pull request is interpolated into a script, and the step that reads pull request files holds no token. The finding is about the gate's logic: main's own copy, unedited, can still be made to post `success` on a commit nobody reviewed.

## Important

**1. Main's copy of the gate posts `success` with no review when `reviews/` is gone and the base lookup finds nothing. `scripts/check_reviews.py:62`, reached from `.github/workflows/review.yml:18-19` and `.github/workflows/review.yml:42-47`.**

Line 62 asks git for `origin/<base>:reviews` inside the pull request's checkout and reads every "not found" as "the base has no reviews folder". With `reviews/` gone from the head, the script then prints `reviews: ok, nothing to review (no out/ or reviews/ folder)` and exits 0. `review.yml:52-53` turns that into `success` and the last step posts it. A writer can make the lookup find nothing in two ways, and neither touches `.github/` or `scripts/`:

- **A base other than main.** `review.yml:18-19` runs for every base, and the script takes the base from `GITHUB_BASE_REF`. Push a base branch that has no `reviews/`. Open a pull request into it from a work branch that also deletes `reviews/`. Main's workflow and main's script run, find no `reviews/` on either side, and post `review: success` on the head commit (run G below). A status belongs to the commit, so it stays when the pull request is retargeted to main. Retargeting is an `edited` event, which is not one of the default activity types, so nothing runs again. The work merges to main with no review and with the gate deleted.
- **A tag named `origin/main`.** The checkout at `review.yml:34-40` fetches every tag (the refspec `+refs/tags/*:refs/tags/*` is in the runner log, see below). Git resolves the short name `origin/main` to `refs/tags/origin/main` before `refs/remotes/origin/main`. Push a tag with that name on any commit that has no `reviews/`, and a pull request into main that deletes `reviews/` gets `success` (run H below).

A base that does not resolve at all gives the same `success` (run I), so the check fails open.

The old step in `checks.yml` has the same line and the same hole (runs H-old and G-old), so this diff did not write the logic. I still count it as Important here for three reasons. `review.yml` is new in this diff and will be the only poster after step two. Its header says a pull request "is still judged by main's version", and here main's version is what grants the pass. And neither route is in the "what this can't stop" note at `review.yml:14-16` or in the description, and moving the status to a GitHub App would not close them.

The retarget step is reasoned from GitHub's documented event types. I did not open pull requests on the real repository to try it.

A fix that closes both routes: stop asking the pull request's checkout what the base has. Under `REVIEW_ROOT`, the script's own checkout is the default branch, so when that checkout has `reviews/`, require it in the pull request. If the git lookup stays instead, spell the ref in full (`refs/remotes/origin/<base>`), fail when it does not resolve, and have `review.yml` post only for pull requests whose base is the default branch.

## Nits

1. **`review.yml:7-8` says a fork's pull request "can't merge while main requires `review`". That is not established.** The required `review` context is pinned to the GitHub Actions app, and a check run counts as well as a status: the required `check` context is satisfied today by the check run named `check`. A job named `review` in a pull request's own workflow is a check run with that name from the same app, and it needs no `statuses: write`. GitHub's troubleshooting page for required status checks (read December 2, 2026) says a check and a status with the same name must both pass. For a branch in this repo the new workflow's status therefore still holds the merge. For a fork the job at `review.yml:23` is skipped and no status exists, so the check run would stand alone. The same page says a job skipped by a conditional reports success. Not tried live. The note at `review.yml:14-16` and the description should name this route too, so a reviewer looks for a job called `review` and not only for `statuses: write`.
2. **`review.yml:4-5` and the description say `pull_request_target` runs the base branch's workflow.** GitHub's events page (read December 2, 2026) says it runs "in the context of the default branch of the base repository", with `GITHUB_SHA` as the last commit on the default branch. For a pull request into main the two are the same. For any other base they are not, which is why the first route in the Important finding reaches main's copy.
3. **`review.yml:51` prints the script's output, which carries file names the pull request chose.** A file under `out/` whose name holds a newline puts a line of the pull request's choosing at the start of a log line, where the runner reads workflow commands (run A printed `::notice::printed by a file name`). The state stays `failure` in that run. The step writes `state` and `desc` to `GITHUB_OUTPUT` afterwards at `review.yml:60-61`, which by my reading of the runner replaces anything a `set-output` command set, but that order can't be checked locally. Wrapping the print in `::stop-commands::` with a random token, or stripping control characters from names in the script, removes the question.
4. **The description's Evidence section lists results without the commands or their output.** `.github/pull_request_template.md` asks for both. The five results do reproduce (see below). The brief check output is not in the description either.
5. **Step two has four places that will say the opposite of what the code does.** `scripts/check_reviews.py:17-19`, `.github/workflows/checks.yml:30-31`, `reviews/README.md:3` and `.claude/agents/reviewer.md:9` all say a pull request is checked with its own copy of the script and workflow. They stay true while the old step runs, and the description defers the docs to step two. Listed so none is missed.

## Pre-existing

- **Any workflow a writer can push can post `review` (`review.yml:14-16`).** The description says this for a pull request's own workflow. It also holds for a workflow on any pushed branch, with no pull request at all. The description is right that only a status source a branch can't use closes it.
- **Earlier commits on main carry personal author addresses (git history, no file).** Four use a local machine hostname as the email and two use a business address. This branch's commit uses the GitHub noreply address, as it should.

## What I was asked to judge

- **Is pull request content run, interpolated, or given a token?** No. Workflow expressions appear only in `with` and `env` blocks (`review.yml:38`, `45`, `64-67`), never inside a script. The gate step's `env` at `review.yml:43-45` has no token, and both checkouts set `persist-credentials: false`. The script runs from the `gate` checkout with `python3 -I`, so a planted `scripts/subprocess.py` is never imported (run 3). The script reads review files and git history and executes nothing from the pull request. A branch name reaches only a file path and a message, and git forbids `..`, a leading slash and control characters in branch names. Git quotes odd file names in the diff listing, and a quoted name is treated as changed, which is the safe direction. The description passes to `gh api` with `-f`, which sends a plain string and does not read files. `desc` is stripped of newlines before it is written to `GITHUB_OUTPUT`, and `state` is one of three fixed words. `.gitattributes` and git config in the pull request's tree can't define a filter or a diff command, and `git diff --name-only` between two commits reads no file content.
- **The one step that has both a token and the pull request's tree is the `pr` checkout at `review.yml:34-40`.** It fetches with the default token while it writes the pull request's files. A pull request's `.gitattributes` can pick a filter the runner already defines, and git-lfs is the one that matters. `actions/checkout` v4 sets `GIT_LFS_SKIP_SMUDGE=1` when `lfs` is off (`src/git-command-manager.ts:658-663` at the `v4` tag, read December 2, 2026), and `lfs` is off here by default, so the filter fetches nothing. Git runs no hooks from a tree and does not write through a symlink during checkout. `persist-credentials: false` removes the token from the checkout afterwards. The `pr` folder is still on disk when the last step runs with `GH_TOKEN`, but that step runs from the workspace root, names the repo in full in its `gh api` path and reads nothing from `pr`. Judged by reading, not on a runner.
- **Symlinks.** A review file that points outside the checkout is not read and posts `failure` (runs 4 and B). One that points inside the checkout is read, and its target then counts as a changed file (run C). A link to `/dev/zero` is not a regular file, so it reads as missing (run E).
- **The reviews/-dropped check and the stale-diff logic under the new event.** Both behave as before when the base is main and no tag shadows it (runs 5, 5c, 3, F). `actions/checkout` with `fetch-depth: 0` fetches every branch to `refs/remotes/origin/*` and every tag, so `origin/main` exists in the `pr` checkout. The `checks` run on this commit (run 46967603218) shows the fetch on a real runner: `+refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/*` plus the pull ref. That run checked out the pull ref and the new workflow passes a bare sha. For a sha the action's source gives the same two refspecs without the pull ref (`src/ref-helper.ts:69-77` and `src/input-helper.ts:91-95` at the `v4` tag). The sandbox uses those refspecs, so it follows the source and does not test it. The exceptions are the Important finding.
- **Can the job name satisfy `review` by itself?** No. A check run is named after its job, and the job is `review-gate` (`review.yml:22`). The workflow's name, `review`, creates no context: the live check run from `checks.yml` is named `check` after its job, not `checks` after its workflow. A skipped `review-gate` on a fork's pull request is a skipped `review-gate`, not a `review`.
- **Are the description's claims accurate?** The five evidence results reproduce. "Nothing deleted" is right: the three removed lines are replaced in place. "The step that reads pull request files holds no token" is right. "A fork's pull request gets no status from the new job" is right by reading `review.yml:23`. The base branch wording is off (nit 2). The list of what the change can't stop is incomplete (Important 1, nit 1).
- **Anything private?** No private repo name, client name, local path or personal email in the diff, the description or the commit. No em dash in the added lines.

## How this was checked

- **Live, read only, December 2, 2026.** Branch protection on main requires `check` and `review`, each pinned to app 15368, and applies to administrators. The head commit has one status, `review` pending, and one check run, `check`, from GitHub Actions. The repository's default token permission is read. Fork pull request approval is set to first-time contributors.
- **Locally, in a throwaway sandbox.** A bare copy of this repo stood in for the remote. The `pr` checkout was built the way `actions/checkout` builds one for a sha with full history: init, fetch all branches and tags, detached checkout. The gate was this branch's `scripts/check_reviews.py`, run as `python3 -I gate/scripts/check_reviews.py` with `REVIEW_ROOT=pr` and the CI variables set as `pull_request_target` sets them. States come from the classifier at `review.yml:52-59`, run with the system grep. This ran on macOS with BSD grep and Python 3.15.2. The runner has GNU grep and its own system Python, which `review.yml` uses without a setup step.
- **By reading only.** Everything about a real runner. `review.yml` has never run, and can't until it is on main. Its YAML parses, and no workflow linter was available.

| Run | Case | Output | Exit | State |
| --- | --- | --- | --- | --- |
| 1 | No review file | `reviews/t-work.md: missing.` | 1 | pending |
| 2 | Ready review naming the reviewed commit | `reviews: ok, Fable review ready for 37a7459` | 0 | success |
| 3 | Gate edited and `scripts/subprocess.py` planted after the review | `reviewed 9729c32, but scripts/check_reviews.py, scripts/subprocess.py changed since` | 1 | pending |
| 4 | Review file is a symlink to a ready file outside the checkout | `not 'Verdict: ready'` | 1 | failure |
| 5 | `reviews/` deleted, base main | `reviews/ is gone on this pull request, but main has it` | 1 | failure |
| 5c | `reviews/` replaced by a file | same as 5 | 1 | failure |
| A | `out/` file name with a newline and a workflow command | four lines, the second is `::notice::printed by a file name` | 1 | failure |
| B | `reviews` is a symlink to the gate checkout's `reviews/`, ready file planted there | `not 'Verdict: ready'` | 1 | failure |
| C | Review file is a symlink to a ready file inside the checkout | `reviewed 9729c32, but docs/r.md changed since` | 1 | pending |
| D | Review file is not UTF-8 | none (traceback on stderr) | 1 | failure |
| E | Review file is a symlink to `/dev/zero` | `reviews/t-work.md: missing.` | 1 | pending |
| F | `Reviewed:` names main's head | `reviewed 46bb125, but .github/workflows/review.yml, docs/zz.md, scripts/check_reviews.py changed since` | 1 | pending |
| G | `reviews/` deleted, base is a branch without `reviews/` | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | success |
| G2 | Same head as G, base main | same as 5 | 1 | failure |
| H | `reviews/` deleted, base main, tag `origin/main` on a commit without `reviews/` | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | success |
| I | `reviews/` deleted, base names no branch | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | success |
| H-old | H with main's current script, run the old way | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | |
| G-old | G with main's current script, run the old way | `reviews: ok, nothing to review (no out/ or reviews/ folder)` | 0 | |

`python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/` prints nine `ok` lines, starting `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`, exit 0.

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P scripts/check_reviews.py
reviews/review-from-main.md: not 'Verdict: ready'. Fix the Important findings and re-run the reviewer.
$ echo $?
1
```
