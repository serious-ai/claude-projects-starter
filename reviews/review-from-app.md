Verdict: ready
Reviewed: 606511ada5af4335c22bd2150b6ca93a01d4c9b3

Round 2, December 2, 2026. Round 1 reviewed `c440b9e` and said changes needed, with one Important finding and five nits. This round covers what changed since: commit `606511a` (`.github/workflows/review.yml`, `.claude/agents/reviewer.md`, `README.md`, `SETUP.md`, `reviews/README.md`, plus round 1's review file) and the rewritten description of pull request 11. I also read the whole diff against main again for a route to a wrong success.

No Important findings. Round 1's Important finding is closed. Two new nits follow, and four points stay unverified until a run can show them.

## Round 1 findings, one by one

- **Important 1, closed.** The comment no longer states the restriction as a fact. `review.yml:17-26` lists the setup in order: restrict the environment, create a statuses-only App, store the key in the environment, then pin. `review.yml:19-20` says GitHub creates the environment unrestricted. `README.md:51` and `SETUP.md:36` point at those steps. A new step at `review.yml:83-94` runs before the token step whenever `REVIEW_APP_CLIENT_ID` is set, and exits 1 unless the environment has custom branch policies on and its rules are exactly one branch rule for the default branch. A copy that stores the key in an open environment now gets a failed run with the reason on every pull request, and no status from the App. `.claude/agents/reviewer.md:9` rates a workflow other than `review.yml` that names `review-gate` or reads `REVIEW_APP_KEY` as Important.
- **Nit 1, fixed.** `reviews/README.md:3` now says GitHub Actions or the repo's review App.
- **Nit 2, not taken.** The deployment records stay. The reason given is fair: `deployment: false` has not been run here, and an invalid key in main's workflow would stop every pull request.
- **Nit 3, fixed.** `review.yml:48` and `review.yml:53` pin `actions/checkout` to `11d5960a326750d5838078e36cf38b85af677262`. The API shows the `v4` tag and `v4.4.0` both point at that commit, and it is signed.
- **Nit 4, left open.** Still untested on a private repo on GitHub Free. Not repeated below.
- **Nit 5, fixed.** The description's Evidence section gives the two commands and their result, says the environment already exists here, and says the first pull request after the merge is the first live run of the `environment:` line. The owner's three decisions are numbered with a recommendation each.

## Nits

1. **`.claude/agents/reviewer.md:9` has a doubled ending.** The last sentence now reads "So is a change anywhere in the diff that lets the `review` status reach success, or an output count as reviewed, without a ready review of the work as it stands is Important." Either the opening "So is" or the closing "is Important" should go.
2. **Nothing says to replace a key that was stored while the environment was open (`review.yml:92`, `review.yml:18-20`).** The check stops main's job from using the key. It can't stop a branch's workflow from reading the key in the time between the owner storing it and the first failed run. Restricting the environment afterwards leaves a copied key valid. The failure message, or step 1 of the header, could say to generate a new key in that case.

## What I was asked to judge

**Is `actions: read` the right permission for the two reads? Verified in GitHub's docs data. Not run on a private repo.**

The step calls `GET /repos/{owner}/{repo}/environments/{environment_name}` and `GET .../deployment-branch-policies`. GitHub's own permission tables in the github/docs source (`src/github-apps/data/fpt-2022-11-28/server-to-server-permissions.json` and `fine-grained-pat-permissions.json`, read December 2, 2026) list both endpoints under the repository permission "Actions" with read access and no additional permission. The Actions token is an installation token, so the server-to-server table is the one that applies. This repo is public, where I expect the reads to work with any token (reasoned), so no run here can show the private case. The step has not run under an Actions token anywhere, since the variable is unset. If the tables were wrong, the reads would fail on a private repo, the step would exit non-zero, and nothing would be posted.

**Can the check be fooled? I found no way to make it pass on an environment that admits another ref.**

- **Run by hand against this repo, with my own login:** the two commands return `true` and `branch:main`, and the comparison passes. This matches the description. It shows the response and the comparison, not what the Actions token may read.
- **Shapes that must be refused.** I ran the step's two jq filters on sample JSON of each shape. The samples are mine, not API responses, and the first two rows are refused on the `custom` value alone, whatever `rules` holds.

| Environment state | `custom` | `rules` | Result |
| --- | --- | --- | --- |
| no restriction (policy is null) | `null` | not fetched | refused |
| protected branches only | `false` | not fetched | refused |
| selected branches, no rules | `true` | empty | refused |
| `main` plus `*` | `true` | `branch:main,branch:*` | refused |
| a tag rule named `main` | `true` | `tag:main` | refused |
| a rule with no type | `true` | `:main` | refused |
| a branch rule named `main,branch:x` | `true` | `branch:main,branch:x` | refused |
| more than 30 rules | `true` | the first page of 30 | refused (reasoned, not run) |

- **A failed read.** I take the step's shell to be bash with exit-on-error, GitHub's default for a `run` step, which I did not confirm in the docs this round. Under it a failed command substitution in an assignment ends the script (`bash -e -c 'x=$(false); echo reached'` prints nothing and exits 1). Without it, the empty value still fails the comparison.
- **Who can change what it reads.** The environment's settings need admin access, and the Actions token has no permission that writes them. `MAIN` comes from the event's repository data, which a pull request can't set.
- **What the check does not see.** It reads the environment's branch policy. It does not read where the key is stored. A key saved as a repo or organization secret named `REVIEW_APP_KEY` would pass the check and be readable from any branch. `review.yml:23-24` says never to store it as a repo secret, and I know of no read the Actions token could make to check that. The check also runs only in main's job, so it reports an open environment and does not close one (nit 2).

**Does anything still fail open? Not that I found.**

- **Variable set, check fails.** The step exits 1, the token and post steps are skipped, and no status is posted from either source.
- **Variable set, check passes, token step fails** (missing key, App not installed, App lacks the permission). Unchanged from round 1: the job ends before the post step.
- **The Actions token posts** only when `steps.app.outputs.token` is empty, which is only when the variable is empty (`review.yml:97`, `review.yml:105`).
- **Between storing the key and switching the pin.** The App posts, main still requires app 15368, and nothing merges. A forged Actions status counts in that window as it does today, and the description keeps the pin on GitHub Actions until the test pull request passes.
- **Wrong success.** `scripts/check_reviews.py` still changes only in its docstring. The new step sits after the script and reads nothing from the pull request.
- **The workflow file parses.** Loaded as YAML, the job has the three permissions, the environment, and six steps with the two `if` conditions on the right steps. I had no workflow linter to run.

**Still unverified.** The first three carry over from round 1 and the fourth is new. None can be run before the merge or before the App exists, and the description says so for the first two.

- That GitHub lets a `pull_request_target` job into an environment restricted to `main`. GitHub's docs say the rule is matched against the run's ref and that this trigger's ref is the default branch. The first pull request after the merge is the first live run. If the job were refused, nothing could merge and the fix would be an environment settings change.
- That a commit status from the App satisfies a pin to the App's id, and that one from GitHub Actions is then turned away.
- That a private repo on GitHub Free runs a job that names an environment.
- That the new check step passes under the Actions token. It first runs when the variable is set. If it refused a correctly restricted environment, unsetting the variable (a settings change) would return the job to the GitHub Actions path.

**Docs and description.** `review.yml:15-28`, `README.md:51`, `SETUP.md:36` and `reviews/README.md:3` match the workflow. The description's new claims (the check, `actions: read`, the pinned checkout, the reviewer rule, the hand-run query result) match what I read and ran.

**Privacy.** The new commit, its message and the description name no private repo, client, local path or personal email. The author and committer match main's history. The pull request has no comments.

**Live, read only.** The head commit's `review` status is `failure`, posted by GitHub Actions from round 1's "changes needed", which is what main's gate should say until this file is committed. The `check` run passed. `python3 -P scripts/check_brief.py` prints `AGENTS.md: ok (5,440 of 16,000 characters, 5 of 5 headings)`.

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P scripts/check_reviews.py
reviews: ok, Fable review ready for 606511a
$ echo $?
0
```
