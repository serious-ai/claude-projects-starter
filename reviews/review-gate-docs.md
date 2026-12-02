Verdict: ready
Reviewed: d847dfb46eaf7922e9403819c8475420b521bf38

Round 2, December 2, 2026. Round 1 reviewed `94af866` and said changes needed, with two Important findings, five nits and one pre-existing note. This round covers what changed since: commit `d847dfb` (`scripts/check_reviews.py`, `.github/workflows/review.yml`, `README.md`, `SETUP.md`, and the removal of `scripts/__pycache__/check_reviews.cpython-315.pyc`). The description of pull request 15 is unchanged. The diff touches `scripts/` and `.github/`, so I read those first, and I ran every round 1 fixture again on the new head looking for a route to a wrong success.

No Important findings. Both from round 1 are closed, and so is the pre-existing note. Two new nits.

## Round 1 findings, one by one

- **Important 1, closed.** The compiled file is gone from the tree, and `scripts/` holds only the two `.py` files. In round 1 I parsed it without running it: it matched a compile of that commit's `scripts/check_reviews.py`, its only embedded file name was the relative `scripts/check_reviews.py`, and it held no local path, user name or email. The blob stays in this branch's first commit, so a squash merge keeps it out of main's history and a merge commit would not. Nothing in it is private either way. The `.gitignore` I suggested was not added. That part was prevention, never the finding, and it is nit 1 below.
- **Important 2, closed.** `git()` takes `strip=True` (`scripts/check_reviews.py:42-46`) and the stale diff alone passes `strip=False` (`scripts/check_reviews.py:107`). The other seven calls keep the strip they had. A path that starts with a tab, newline, carriage return, vertical tab, form feed, `0x1C` or `0x1F` no longer reads as an exempt path: each one, in front of `out/reviews/x.md` and in front of the branch's own review file, gave success on `94af866` and gives pending or failure on this head. Table below.
- **Pre-existing note, closed.** A leading space on the first changed path gave success on main and on `94af866`. It gives pending on this head.
- **Nit 1, fixed.** `README.md:51` says "do one thing before that first pull request" and `SETUP.md:36` says "before that first pull request". Both now agree with `review.yml:15` ("needs one setting first").
- **Nit 2, left open.** Whether another workflow file's `pull_request_target` stays blocked once a repo has this policy is still not stated by GitHub's docs and still untested, since the test needs a second such workflow on main. The policy's own condition names one file. Not repeated below.
- **Nit 3, left open.** A changed path with a newline in its name still gives failure where main gives pending, and a name with a byte that isn't UTF-8 still raises `UnicodeDecodeError`. Both fail closed. Not repeated below.
- **Nit 4, left open.** The description's evidence is still prose with no pasted commands or output. Not repeated below.
- **Nit 5, fixed.** The command at `review.yml:18` now posts to `'repos/{owner}/{repo}/actions/policies'` and line 17 says to run it from a checkout. I ran a read-only GET with the same placeholders from this checkout and it returned this repo's one policy, so `gh` fills them from the checkout's remote. Run outside a checkout, the same GET stops with "unable to expand placeholder in path", so the command can't land on some other repo. The payload is unchanged: valid JSON, and each of its four keys still equals the live policy. I did not run the POST.

## Nits

1. **Nothing stops the compiled file coming back.** The repo still has no `.gitignore`, so one `python3 -m py_compile` or one import of the script followed by `git add -A` commits `scripts/__pycache__/` again. The call for this round's check uses `-B`, which only helps a caller who remembers it. A one-line `.gitignore` (`__pycache__/`) holds it for every copy of the template. I don't rate it Important: the tree is clean now, and a stray compiled file is a mess, not a way past the gate.
2. **The description doesn't cover this round's commit.** It still lists only round 1's changes. Missing: the `strip=False` fix and what it closes, the removed compiled file, the reordered public-repo step and the placeholder form of the command. The "What was deleted" section should name the compiled file.

## What I was asked to judge

**Does the `strip=False` change close the hole without moving anything else?**

Yes. Each row is a throwaway repo with a ready review and then one more commit, run with `-I` through the workflow's classify lines (`review.yml:73-88`, unchanged in this commit) with the variables `pull_request_target` sets. I ran the rows a second time as a local run, apart from the three rows of extra prefixes (carriage return through space and tab), and got the same state.

| Changed after the ready review | main | `94af866` | this head |
| --- | --- | --- | --- |
| nothing, review file not yet committed (a true empty diff) | success | success | success |
| nothing but the commit that adds the review file | success | success | success |
| the branch's own review file, edited again | success | success | success |
| `out/reviews/x.md` added | success | success | success |
| `SETUP.md` | pending | pending | pending |
| `my file.md` (a space inside) | pending | pending | pending |
| `README.md` moved to `out/reviews/moved.md` | pending | pending | pending |
| `work.txt` moved to `reviews/other.md` | pending | pending | pending |
| `reviews/README.md` | pending | pending | pending |
| `out/reviewsx` | pending | pending | pending |
| space, then `out/reviews/x.md` | success | success | pending |
| space, then `reviews/feat.md` | success | success | pending |
| tab, then `out/reviews/x.md` | pending | success | pending |
| newline, then `out/reviews/x.md` | pending | success | failure |
| carriage return, then either exempt path | pending | success | failure |
| vertical tab, form feed, `0x1C` or `0x1F`, then either exempt path | pending | success | pending |
| space and tab, then either exempt path | pending | success | pending |
| U+00A0, then `out/reviews/x.md` | pending | pending | pending |
| `reviews/feat.md` plus a trailing space | success | pending | pending |
| `zz` plus a trailing space | pending | pending | pending |
| `a`, newline, `b.md` | pending | failure | failure |
| `café.md` | pending | pending | pending |
| a name with the byte `0xE9` alone | pending | failure | failure |
| `out/reviews/é.md` | pending | success | success |
| `q"x.md` | pending | pending | pending |
| branch `é-test`, nothing after | pending | success | success |
| branch `é-test`, then `SETUP.md` | pending | pending | pending |
| branch `q"x`, nothing after | pending | success | success |
| branch `q"x`, then `SETUP.md` | pending | pending | pending |
| review says changes needed | failure | failure | failure |

- **Every success on this head is one the rules allow:** no change, the branch's own review file, or a path truly under `out/reviews/`. The comparison at `scripts/check_reviews.py:113` now sees each path byte for byte as git holds it.
- **The newline and carriage-return rows read failure, where the note for this round says pending.** The script reports the path as changed and exits 1, which is the fix working. The name then breaks the message over two lines, and the workflow reads a line it doesn't know as failure. That is round 1's nit 3 again, and it fails closed.
- **Renames stay off, an empty diff still gives an empty list, and a `Reviewed:` commit that doesn't exist still gives failure** before the diff is tried.
- **The old-branch wording still holds on this head.** A branch cut from the commit before `reviews/` first appeared gives pending with the new message, success once it commits a ready review without merging main, and a branch cut from current main that deletes the folder gives failure.

**Is the `.gitignore` still Important?** No. See nit 1.

**The docs.** `README.md:51`, `SETUP.md:36`, `reviews/README.md:3` and `review.yml:15-19` now tell the same story in the same order: on a public repo, allow the event before the first pull request, with the command at the top of `review.yml`. Nothing else in the Markdown changed in this commit.

**The workflow.** Comment text only, at `review.yml:17-18`. The file still parses as YAML with one job and six steps, and no step changed, so round 1's reading stands: nothing in the job runs, imports or sources a file from the pull request's checkout.

**Privacy.** The new commit's diff and its full message (a subject line and one co-author trailer) name no private repo, client, local path or personal email. Author and committer use the same GitHub noreply address as before.

**The checks.** `python3 -B scripts/check_brief.py AGENTS.md examples/*.md` prints ok for all nine files. On the new head the pull request's `check` run passed and its `review` run posted pending, as it should before this file is committed.

## The check on this branch

Run after this file was written, before it was committed:

```
$ python3 -P -B scripts/check_reviews.py
reviews: ok, Fable review ready for d847dfb
$ echo $?
0
```
