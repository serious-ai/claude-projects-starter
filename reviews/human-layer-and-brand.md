Verdict: ready
Reviewed: 5e771d0c00c302df49867aec6a9fd13f4e20f56c

Round 2. Covers only what changed between `c1f614a` (round 1) and `5e771d0`: `DEFAULTS.md:36` and the removal of the "Documents people read" section from `REVIEW.md`. Against `origin/main` the branch now touches `AGENTS.md` and `DEFAULTS.md` only. `REVIEW.md` is back to main's text, and nothing under `scripts/`, `.github/` or `.claude/agents/` changed.

Checks run on the head commit:

- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,695 of 16,000 characters, 5 of 5 headings)`.
- `git diff c1f614a 5e771d0` shows the two changes named above and no others.

## Important

None.

Round 1's Important finding is closed. The blocking review rule that pointed at an undefined brand kit is gone from `REVIEW.md` (`git diff origin/main...HEAD -- REVIEW.md` is empty), so no adopter inherits it through `SETUP.md:22`. The rule now lives only at `DEFAULTS.md:36`, as an owner line, with the brand kit in brackets and described ("the file or skill that holds your colors, fonts and logo").

## Nit

1. **`DEFAULTS.md:36` now has no enforcement behind it.** The line sits one below `DEFAULTS.md:35` ("a rule that has to hold every time ... becomes a check, not another line of instructions") and is itself only a line of instructions. That is a fair trade for a template, since the owner decides whether it becomes a check. Worth one clause if the owner means it to hold every time.

Round 1's other nits on this line are closed: "who each person is" is now "who decides", and "Keep the rule in a plugin, where every project gets it" is deleted.

## Pre-existing

Carried from round 1 for the record, since that file was deleted. Not re-reviewed and not blocking.

1. **The claim this branch corrects is still stated elsewhere**: `README.md:57` and `:60`, `docs/project-guardrails.md:19`, `:23`, `:25` and `:70`, `docs/moving-from-claude-code.md:3`, `:14` and `:32`. `AGENTS.md:3` and `SETUP.md:55` send readers to `docs/project-guardrails.md`. The December 3, 2026 observation was a plugin's hooks firing in a project cloud thread, which falsifies the blanket rows but not the lines about hooks committed to a repo, so those need a dated re-check before they are rewritten.
2. **`AGENTS.md:59` is unchanged from round 1** (the thread's choice). The "so" follows less tightly than before, because the sentence no longer mentions hooks while `AGENTS.md:23` and `DEFAULTS.md:14` still rely on local hooks. Round 1 rated this a Nit.

## For the pull request

- No pull request existed at round 1, and this round did not check again. `AGENTS.md:53` keeps any change to `AGENTS.md` with the owner, so the `AGENTS.md:59` edit belongs under "Decisions for the owner".
- "What was deleted" should name the two hook sentences removed from `AGENTS.md:59` and `DEFAULTS.md:20`.
- Nothing private to a person or business is in the diff.
