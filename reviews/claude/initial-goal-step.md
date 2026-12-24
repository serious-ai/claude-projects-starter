Verdict: ready
Reviewed: 4e37de333f43da23de835452c9ff20955e47d979

Round 1 review of branch `claude/initial-goal-step`, "Add the project goal line to setup and fix the instructions path" (3 files, no pull request yet). Judged against https://code.claude.com/docs/en/claude-projects.md (read December 24, 2026) and a screenshot of Project settings, Memory taken the same day.

## Important

None.

## Nit

1. **The goal line needs a date the interview never asks for.** `SETUP.md:26` builds the line "from the brief's Goal and Working means lines" with "a number and a date". No Goal or Working means line in `AGENTS.md:11-13` or the nine `examples/` briefs names a calendar date, and question 1 (`SETUP.md:9`) asks only for "an outcome for the next quarter" and how they'd know it's working. Claude following it cold has to make one up. The sign-off at `SETUP.md:27` gives the person a chance to catch it, so this doesn't block. Fix: ask "by when, and what number says it worked?" in question 1.
2. **The no-Git page never says where the instructions go.** `docs/start-without-git.md:9` says "paste it as the instructions", then "When you create a Claude Project, put the goal in one line". The docs say instructions are set after the project exists, in Project settings, General. `README.md:42` sends people to this page first, so they reach the step before they see the path at `README.md:39`. Fix: put the goal first, then "once it exists, paste the brief into Project settings, General, Project instructions".

## Pre-existing

1. **Repo skills do load in cloud threads now.** `README.md:57`, `docs/moving-from-claude-code.md:16` and `docs/project-guardrails.md:18` say they don't. The docs say skills, agents and commands under `.claude/` load from every repository, except in cases such as threads started before October 1, 2026 and self-hosted environments.
2. **Settings can't be changed from the phone app.** `SETUP.md:49` offers "web, desktop or phone app", and the steps after it use Project settings. The docs say project settings change at claude.ai/code or in the desktop app. The new **Initial goal** click at `SETUP.md:50` has the same limit.
3. **Plugins aren't added in Project settings.** `docs/moving-from-claude-code.md:10` and `docs/project-guardrails.md:21` say they are. The docs put them at claude.ai/customize/plugins, and the settings reference lists no plugin setting.
4. **The Library is called the Context tab in the docs.** `README.md:40` and `docs/start-without-git.md:10` say "Library".

## What I checked

- **Goal at creation:** the docs name the field **What do you want to work on?**, optional, "one line that becomes the project's goal", and say "Claude in the conversation works toward it". `README.md:49`, `SETUP.md:50` and `docs/start-without-git.md:9` match.
- **Goal afterward:** the settings reference lists **Initial goal** under Memory, and the screenshot shows it there. `README.md:49` and `SETUP.md:50` match.
- **Instructions:** the docs give Project settings, General, Project instructions, and the screenshot says "To tell Claude how to work, use project instructions in General." `README.md:39` and `SETUP.md:52` match. The removed "instructions box when you create a Claude Project" was wrong, since that dialog has no such box.
- **Leftovers:** a search of every Markdown, Python and workflow file outside `reviews/` finds no other line that puts the instructions under Memory or the goal anywhere else.
- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,786 of 16,000 characters, 5 of 5 headings)`, and all nine `examples/*.md` briefs pass. `git diff --check` is clean.
- Nothing in `scripts/`, `.github/`, the reviewer file, `REVIEW.md` or `AGENTS.md` changed, so the review gate is unaffected. The added lines hold no client name, private repo name, local path or email.
