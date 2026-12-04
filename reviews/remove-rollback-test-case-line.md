Verdict: ready
Reviewed: 1e5474fcf72e14c4fb6873e5045d4c46ff8e010e

Round 1 review of pull request 20, "REVIEW.md: delete the unused rolled-back test case line", head `1e5474f`, base `1553481` (main), December 4, 2026.

## Important

None.

## Nit

1. **The description skips the pull request template.** `AGENTS.md:63` says every pull request follows `.github/pull_request_template.md`. The description is one paragraph with no "What changed", "Evidence", "What was deleted" or "Decisions for the owner" headings, and it pastes no command output, so under `AGENTS.md:37` its claims count as unchecked. Pull request 19 used the template. Fill in the four sections: the deleted sentence goes under "What was deleted", the `check_brief.py` run below under "Evidence", and "none" under "Decisions".
2. **The description lists this repo among the other repos.** It says the same deletion "lands in claude-projects-starter, f28-build-audit and apa-impact-challenge", but this pull request is the claude-projects-starter one. The two sibling pull requests exist (serious-ai/f28-build-audit#20 and serious-ai/apa-impact-challenge#24, both open with the same title). Name those two instead, so the sentence reads as the drift fix it is.

## Pre-existing

None found in the lines this change touches.

## What I checked

- **The diff is one sentence in one file.** `git diff origin/main...HEAD` changes only `REVIEW.md:40`, dropping the second sentence of "Keep it current". No file in `scripts/`, `.github/`, `.claude/agents/reviewer.md` or `AGENTS.md` changes, so nothing here touches how the `review` status reaches success.
- **"It was never used" holds in this repo.** `grep -rniE "roll(ed)?[- ]?back|test case"` across the worktree (excluding `.git`) returns only `REVIEW.md:9`, the unrelated "can't be rolled back" failure line. No reviewer test-case file or folder exists, and nothing else in the repo points at the deleted sentence. `git log -S"rolled back" -- REVIEW.md` shows the sentence arrived with `a76a62c` and leaves with this commit, with no use in between.
- **The checks `AGENTS.md` names pass.** `python3 scripts/check_brief.py AGENTS.md $(ls examples/*.md)` (the `checks.yml` command) prints `ok` for `AGENTS.md` (5,692 of 16,000 characters, 5 of 5 headings) and all eight example briefs, exit 0. The repo has no other tests.
- **The rest of `REVIEW.md` still stands.** "Keep it current" keeps its first sentence, and the file still has every section the reviewer reads.
