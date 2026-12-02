Verdict: changes needed
Reviewed: c440b9eb75edf7add183b03753efe17a92805e84

Round 1, December 2, 2026. Reviewed `git diff origin/main...HEAD` (one commit, four files, 22 lines added and 8 removed) and the description of pull request 11.

One Important finding, five nits. The workflow change itself holds on this repo: I found no route in the diff that lets `review` reach success here without a ready review. The Important finding is in what a copy of the starter is told about the App path.

## What I read

- **The repo, live, December 2, 2026.** The `review-gate` environment exists (created 2026-12-02T22:25:09Z) with custom branch policies on and one policy, `main`, type `branch`. It holds no secrets. The repo has no variables. Main requires `check` and `review`, each pinned to app 15368, and applies to administrators. The head commit has one status, `review`, pending, posted by `github-actions[bot]`.
- **The action.** `gh api repos/actions/create-github-app-token/git/ref/tags/v3.4.0` returns commit `f418cff399f7aef4c2f0ad47e25ca7a6abbdd6fc`, the SHA at `review.yml:78`. It is the release commit of November 18, 2026, signed, and v3.4.0 is the latest release. I read `action.yml`, `main.js`, `lib/main.js` and `lib/post.js` at that commit, and searched the built `dist/main.cjs` the job runs for the same private-key error and installation lookup. Both are in it.
- **GitHub's docs, from the github/docs source, read December 2, 2026:** "Deployments and environments", "Manage environments", "Control deployments", "Events that trigger workflows", "About protected branches", and the REST description of branch protection. Also the GitHub changelog entry of November 7, 2025, "Actions pull_request_target and environment branch protections changes", in effect since December 8, 2025. I read the changelog through a fetch tool's summary, so I cite it for the date and the direction of the change and rest the argument on the docs pages.
- **The checks.** `python3 -P scripts/check_brief.py` prints `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`. The pull request's `check` and `review-gate` runs passed.

## Important

1. **A copy is told the environment already keeps other branches out, and it doesn't (`.github/workflows/review.yml:16-17`).** The comment says "That environment lets only main's workflows in, so a pull request's own workflow can't read the key." That is true on this repo because the owner set a `main` branch policy by hand. It is false in every copy. GitHub's "Manage environments" page says a workflow that names a missing environment creates it, with no protection rules and no secrets. The comment is the only setup text for the App path that ships with the template. `README.md:51` and `SETUP.md:36` still describe only the GitHub Actions source, and `reviews/README.md:3` points back to `review.yml`. The pull request description states the step ("A repo that wants the App path restricts that environment to `main`"), and a description doesn't travel with the template.

   What happens: someone copies the starter and the first pull request creates `review-gate` with no restriction. They read the comment, create an App, set `REVIEW_APP_CLIENT_ID`, store `REVIEW_APP_KEY` in the environment and pin `review` to the App. A thread then pushes a branch whose workflow runs on `push`, names `environment: review-gate`, mints a token with the key and posts `review` success on its own head commit. The status comes from the App, so the pin counts it and the pull request merges with no ready review. The owner believes the App path closed that hole. The key also mints tokens for every other repo the App is installed on, so one unrestricted copy exposes the rest.

   To fix: write the restriction as a step that comes before the key, in the comment and wherever setup is told (`README.md:51`, `SETUP.md:36` or a short section they link). Say GitHub creates the environment open, that the owner sets Deployment branches and tags to selected branches with one branch rule for the default branch before storing the key, and that the App needs Commit statuses write and nothing else. `.claude/agents/reviewer.md:9` could also name the new route: a pull request workflow that names `environment: review-gate` or `REVIEW_APP_KEY` is Important. A check would hold better than the sentence. A step ahead of the token step could read the environment through the API and fail when `REVIEW_APP_CLIENT_ID` is set and the branch policy is anything other than the default branch alone. I have not tested which permission the Actions token needs for that read on a private repo.

## Nits

1. **`reviews/README.md:3` now says two things.** The new sentence says a repo with a review App requires `review` from the App. Three sentences later the paragraph still says "The status holds a merge only when branch protection on main requires `review` from GitHub Actions."
2. **`review.yml:34` adds a deployment record on every run.** GitHub's docs say a job that references an environment creates a deployment object and deployment statuses, and that the environment is displayed on the repo's main page. Every opened, pushed or reopened pull request will add one, here and in every copy. It should land on main's latest commit, since that is the job's `GITHUB_SHA`. That part is reasoned. "Control deployments" documents `environment: {name: review-gate, deployment: false}`, which skips the record and keeps secrets and branch policies. I have not run it.
3. **`review.yml:40` and `review.yml:45` use `actions/checkout@v4`, a tag that can move, in the job that now holds the key.** The new action is pinned to a commit and these two are not. An earlier step that turned hostile could change `GITHUB_PATH` or `GITHUB_ENV` and catch the key or the token in the later steps. `permission-statuses: write` at `review.yml:82` narrows the token, and the key itself can mint a token with everything the App is granted on every repo it is installed on.
4. **"Nothing changes" without the variable is untested on a private repo on GitHub Free, which is the copy `README.md:46` and `SETUP.md:33` create.** "Manage environments" says Free accounts can configure environments only for public repositories, and that on a repo turned from public to private the configured rules and secrets are ignored. Neither page says what a job that names an environment does there. I expect it runs. Until a run on such a copy shows it, the description's claim is unverified.
5. **The description's Evidence section has no command or output, and it leaves out two facts.** `.github/pull_request_template.md` asks for commands and their output. The section doesn't say the `review-gate` environment and its `main` policy already exist on this repo, set outside the pull request. "Decisions for the owner: None" sits beside "Creating the App and storing its key are the owner's steps", and the brief keeps account creation with the owner (`AGENTS.md:53`). Those steps, and the switch of the pin from 15368 to the App, belong in the list as numbered decisions.

## What I was asked to judge

**Does the `main` branch policy admit this job and refuse every other ref? Reasoned from GitHub's docs. Not run.**

"Deployments and environments" says a selected-branches rule is matched against the workflow run's `GITHUB_REF`, and gives `refs/pull/*/merge` as the rule that would let `pull_request` runs in. "Events that trigger workflows" lists `GITHUB_REF` for `pull_request_target` as the default branch, and for each other trigger as below. The changelog entry describes the same behavior for environment rules.

| Trigger | Whose workflow file | `GITHUB_REF` | Passes a `main` branch rule |
| --- | --- | --- | --- |
| `pull_request_target` | default branch | default branch | yes |
| `pull_request`, `pull_request_review`, `pull_request_review_comment` | the pull request's | `refs/pull/N/merge` | no |
| `pull_request` closed by a merge | the branch merged into | that branch | only after a merge into main, which the gate already held |
| `push`, `create` | the pushed branch's | the pushed or created ref | only main, and protection stops a push there |
| `workflow_dispatch` | the dispatched ref's | the branch or tag dispatched | only main |
| `merge_group` | the merge group's | the merge group's ref | no, and no merge queue is on |
| `deployment`, `deployment_status` | the deployed commit's | the branch or tag deployed, empty for a bare SHA | only for main's own commit. The empty case is not covered by the docs |
| a tag named `main` | the tag's | `refs/tags/main` | no, the policy here is type `branch` (read from the API) |
| `schedule`, `workflow_run`, `issue_comment` and the other default-branch events | default branch | default branch | yes, and they run only main's files |

No row lets a file written on a branch be judged as `main`. The job's `if` at `review.yml:29-32` already limits it to pull requests into the default branch.

This can't be run before the merge. `pull_request_target` uses main's copy of `review.yml`, and main's copy has no `environment:` line yet, so run 46984915670 on this pull request did not touch the environment. The first pull request after the merge is the first live test. If GitHub refused the job, no pull request would get a `review` status and none could merge while protection applies to administrators. The way out would be a settings change (the environment's branch policy), since a fix could not merge either.

**Fallback and fail-closed. Read in the action's source and matched in its built bundle. The workflow's behavior around it is reasoned, since no run has used the App path.**

- **Variable set, secret missing.** `main.js` at the pinned commit throws on an empty `private-key` input and fails the step. The post step has no `if`, so it is skipped and no status is posted.
- **App not installed on the repo.** `lib/main.js` asks `GET /repos/{owner}/{repo}/installation`. A 404 is not retried (only 5xx and network errors are), the step fails and no status is posted. The same holds when the App lacks Commit statuses write.
- **When the Actions token is used.** `steps.app.outputs.token` is empty only when the step was skipped, which is only when the variable is empty (`review.yml:77`, `review.yml:85`). A failed token step ends the job before the post step.
- **Variable removed after protection is pinned to the App.** GitHub Actions posts, the pin ignores it, and nothing merges. Closed.
- **Between setting the variable and switching the pin.** The App posts, main still requires 15368, and nothing merges until the pin moves. A forged Actions status counts during that window exactly as it does today.
- **Wrong success.** `scripts/check_reviews.py` changes only in its docstring (`check_reviews.py:19-21`). State is still set by the script's exit code, and the App token is minted after the script has run.

**The action and the key.** The action is GitHub's own (`actions/`), pinned by commit, and the commit is the v3.4.0 tag. The token is limited to this repo (no `owner` or `repositories` input) and to commit statuses, and the action's post step revokes it. Nit 3 covers the rest of the job.

**`environment:` in a fresh copy.** GitHub creates the environment on first use with no rules and no secrets, per "Manage environments". With no key in it nothing can be read. The harm is the open environment being trusted later (Important 1), the deployment records (nit 2) and the untested Free private case (nit 4).

**Does an App's commit status satisfy an `app_id` pin? Reasoned, unverified.** The REST description of `checks[].app_id` calls it the App that must provide the check, with -1 allowing any app to set the status. "About protected branches" says that once a source App is selected, a status set by any other person or integration doesn't allow the merge. On this repo the Actions token's commit status is accepted under the 15368 pin, so a commit status from the pinned App counts. That a status from another source is turned away rests on the docs alone, and no earlier review in `reviews/` records a turned-away status. No status from the new App exists to test, since the App doesn't exist. The description's plan (a ready review, a forged Actions success, and a pull request workflow that asks for `review-gate`) is the right test, and the protection switch should wait for it.

**Docs and description.** `review.yml:15-21`, `check_reviews.py:19-21` and `.claude/agents/reviewer.md:9` match the workflow, apart from Important 1 and nit 1. The description's claims about the pin, the token's scope, the unset variable and the pending status all match what I read.

**Privacy.** The diff, the commit message and the description name no private repo, client, local path or personal email. The commit's author and committer use the same GitHub noreply address and name as main's history. The pull request has no comments. The other repos that received the environment are not named anywhere.

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P scripts/check_reviews.py
reviews/review-from-app.md: not 'Verdict: ready'. Fix the Important findings and re-run the reviewer.
$ echo $?
1
```
