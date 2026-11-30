Verdict: ready
Reviewed: f9198951ed2cf61d4431d02c0e150e887c8c243d

Round 1, November 30, 2026. This round covers the one commit on the branch against main: `.github/workflows/checks.yml` (29 lines added, 2 removed) and one line each in `README.md`, `docs/start-without-git.md` and `reviews/README.md`. Read with `AGENTS.md` and `REVIEW.md`. `scripts/check_reviews.py` is unchanged.

No Important findings. The gate holds on every path tested: `success` is posted only when `scripts/check_reviews.py` exits 0, every other outcome is `pending` or `failure`, and a status that fails to post fails the job and leaves the required `review` status missing. Five optional nits and three pre-existing notes follow. The first nit and the first pre-existing note are about copies of this template, which start with no branch protection.

## How this was checked

- **Live, on the reviewed commit.** The GitHub API for the commit's statuses and check runs, the workflow run and its log, the pull request, and branch protection on main, all read on November 30, 2026.
- **Against the sibling repo.** The step at `.github/workflows/checks.yml:23-50` is byte for byte the step on main in `serious-ai/payer-check` (1,688 bytes, `cmp` finds no difference), and the two copies of `scripts/check_reviews.py` are identical. That repo merged the step in its pull request 12. The same bytes have posted `success` there on a real runner twice: on the pull request's head commit once its review was committed, and on the merge commit after the push to main.
- **Locally.** The script at `.github/workflows/checks.yml:34-50` was taken as committed and run under `bash -e` against the real `scripts/check_reviews.py` in a throwaway copy of this branch, with a stand-in for `gh` that records its arguments and can be told to refuse. This ran on macOS with bash 3.2 and BSD grep. The runner uses a newer bash and GNU grep.
- **By reading only.** What happens on a pull request from a fork, and which GitHub plans allow protected branches on a private repository (GitHub's workflow syntax and plans pages, read November 30, 2026).

One path has run on a real runner in this repository so far: review missing, status `pending`. Committing this file will be the second: review ready, status `success`.

## The goal, point by point

- **It waits without failing.** The one workflow run on the reviewed commit ended in success. Its log prints the script's "missing" line, then `review status on f9198951ed2cf61d4431d02c0e150e887c8c243d: pending`. No failed run means no failure email.
- **The status is on the pull request's head commit.** The one status on `f919895` is `review`, state `pending`, description "Waiting for a Fable review of f919895", posted by the GitHub Actions app, with a link to the run. Line 31 takes the head sha from the event, so the status lands there although the job checks out the merge commit.
- **Main requires it.** Branch protection on main lists `check` and `review`, each pinned to the GitHub Actions app, and applies to administrators. GitHub reports the commit's combined state as pending.
- **`check` stays required, and that is right here.** The same job runs the brief check first, at lines 21-22. If the brief check fails, the review step never runs and `review` is never posted, so both required names block.
- **Success needs exit 0.** Lines 39-40 are the only place that sets `success`, and the test there reads the script's exit code and nothing else.
- **A failed post fails closed.** With the stand-in `gh` refusing, the step exited 1 whether the state was `success` or `failure`.
- **Permissions are the minimum.** Lines 11-13 give the job read access to contents and write access to statuses. The run log lists exactly Contents read, Metadata read and Statuses write. The repository default for the token is read. The token is the built-in one, passed at line 32, and no secret was added.
- **No injection path found.** Workflow expressions appear only in the `env` block at lines 30-32 and never inside the script. The status fields go to `gh api` with `-f`, which sends plain strings.
- **`scripts/check_reviews.py` is unchanged.** `git diff origin/main...HEAD -- scripts/` is empty.
- **The brief check passes.** `python3 scripts/check_brief.py AGENTS.md` plus the eight files in `examples/` prints nine `ok` lines locally, starting `AGENTS.md: ok (5,375 of 16,000 characters, 5 of 5 headings)`. The run log shows the same nine lines.
- **The docs no longer say the script fails a pull request.** A search of the Markdown files for "fail" and "require", leaving out the earlier review in `reviews/`, finds no line that says `scripts/check_reviews.py` fails a pull request. The "fails" at `README.md:52` describes the brief check, which does fail a run. No file tells a user to require only `check`. `README.md:87` tells a new user to require `review`.
- **Nothing private** in the commit, its message or the pull request description. No em dash and no semicolon in the added prose.

## Local runs

Each row is a run of the committed step against real script output. "Fails" means the step exits 1.

| Case | Status posted | Job |
| --- | --- | --- |
| This branch as committed, review file missing | pending | passes |
| A ready review naming `f919895`, committed on top | success | passes |
| The same, with the post refused | none | fails |
| Ready review, `README.md` changed since | pending | passes |
| Review says changes needed, and files changed since | failure | fails |
| Ready review with no `Reviewed:` line | failure | fails |
| Ready review whose `Reviewed:` commit is not in the checkout | failure | fails |
| The round-three verdict line from `.claude/agents/reviewer.md` | failure | fails |
| Empty review file | failure | fails |
| Review file that is not valid UTF-8 (nothing on standard output) | failure, with the fallback description | fails |
| `out/` file with no review, and the branch review missing | pending | passes |
| `out/` review not ready, and the branch review missing | failure | fails |
| No `reviews/` folder, `out/` review not ready | failure | fails |
| No `reviews/` folder, `out/` review ready | success | passes |
| Neither folder | success | passes |
| Push to main with nothing to review | success, on the main commit | passes |
| Push to main with an unreviewed `out/` file | pending, on the main commit | passes |
| Head branch named `main` or `master`, `reviews/` present, no review file | success | passes |

## Nit

1. **Three places state the hold as already in place, and a copy of this template starts without it.** `reviews/README.md:3` and `.github/workflows/checks.yml:27-28` say branch protection requires `review`, and `docs/start-without-git.md:19` says the script "holds any work". All three are true in this repository and untrue in a fresh copy until its owner adds the rule. `README.md:87` is the one line that tells a new user to add it, at the end of a table cell. In a copy with no rule, a pull request with no review now shows a green `check` run and a yellow `review` status, and the merge button works. Before this change the same pull request showed a failed run. Writing the three as an instruction ("require `check` and `review` in branch protection, or nothing holds the merge") would close it.
2. **The docs promise more waiting than the step gives.** `reviews/README.md:3` says the pull request "waits without a failed run", and `README.md:87` says the status is "pending until then". Both hold only while the review is missing or out of date. Two cases fail the run, and the gate holds in both:
   - After a review that says changes needed, every push fails the run until a new verdict is committed, because the script reads the verdict before it looks at what changed. A malformed or unreadable review file does the same.
   - After a force-push that drops the reviewed commit, `scripts/check_reviews.py:63-64` prints the message it prints for a malformed `Reviewed:` line, and `.github/workflows/checks.yml:41` can't tell the two apart. The review is only out of date, and the status says `failure`.
3. **A pull request from a fork can never turn `review` green.** `.github/workflows/checks.yml:47-48`. GitHub gives pull request runs from forks a read-only token, and the block at lines 11-13 can't raise it. By reading, the post is refused, the step exits 1, `check` fails and `review` stays missing. Before this change a fork pull request with a ready review passed. It fails closed, and this repository has no forks today. One line in `README.md` saying an outside change needs a maintainer to push the branch here would set the expectation.
4. **On a run that checks no branch review, the status still says one is ready.** `.github/workflows/checks.yml:40` and `:42`. The script skips the branch review on a push to main, so the step posts `success` with "Fable review ready for" the main commit on every merge. A copy that removed both review folders gets the same on every pull request. An unreviewed `out/` file pushed straight to main gives a passing run and a `pending` status on a commit that nothing gates, where the main run failed before this change. None of this changes what can merge. A different description on those runs would keep the status true.
5. **Two things in the pull request description.**
   - It says every push to a pull request failed the review gate and sent an email each time. All 14 workflow runs in this repository ended in success, so that never happened here. The sibling repo's run list shows eight failed `checks` runs on pull requests, which is where the emails came from. "Would fail" is the accurate wording for this repository.
   - It has no evidence section and uses its own headings. `.github/pull_request_template.md:5-11` and `AGENTS.md:62` ask for the commands run and their output. The commit's status list, the run list and the required checks on main are the evidence to paste, with the output of `python3 scripts/check_reviews.py` once this file is committed (`AGENTS.md:33`).

## Pre-existing

1. **Setup never turns branch protection on.** `SETUP.md:31-35` creates a private copy and pushes the brief, and `README.md:46-50` does the same by hand. Neither has a step for branch protection. GitHub's plans page lists protected branches in private repositories under Pro, not Free, so a copy on the Free plan can't add the rule at all. It was the same before this change, and this change raises the stakes: with no rule, an unreviewed pull request used to show a red run and now shows a green run with a pending status. A setup step, plus a line on what to do where protected branches aren't available, is a follow-up.
2. **A pull request from a branch named `main`, `master` or `HEAD` gets no review check.** `scripts/check_reviews.py:50-53`. The script skips those names and exits 0, and `.github/workflows/checks.yml:39-40` turns exit 0 into `success`. Run locally on this branch with the head name set to `main` and then `master`, and no review file for either, the step posted `success` both times. With any other head name the same run posted `pending`. Before this change the `check` job passed the same way. From a fork, the refused post in nit 3 closes it. From a branch inside the repository it takes write access.
3. **A pull request runs its own copy of the workflow and the script.** A change to `.github/workflows/checks.yml` or `scripts/check_reviews.py` could post its own `success`. It was the same before this change, and the reviewer reading the diff is the check on it.

## Limits

- The local runs used macOS bash 3.2 and BSD grep. The pattern at line 41 uses nothing that differs between BSD and GNU grep, and the one path the real runner has taken here matched the local result.
- The fork behaviour and the plan limits rest on GitHub's documentation, not on a run.
- The push-to-main status has not run in this repository. It has run on a real runner in the sibling repo with the same bytes, and the first push to main after the merge will show it here.
- No other pull request is open, so nothing else is waiting on a `review` status it can't get.
