Verdict: ready
Reviewed: d9e28a7821e55f851f45078b2e588f96488886bf

Round 2 review of branch `claude/initial-goal-step`, "Add the project goal line to setup and fix the instructions path" (no pull request yet). It covers only what changed since round 1 (`4e37de3`): `SETUP.md`, `docs/start-without-git.md` and the round 1 review file.

## Important

None.

## Nit

None new. Both from round 1 are fixed:

1. **The interview now asks for the number and the date.** `SETUP.md:9` asks for "the number and date that say it worked", and `SETUP.md:26` builds the goal line from that answer, so Claude no longer has to make up a date.
2. **The no-Git page now says where the instructions go, in the right order.** `docs/start-without-git.md:9` puts the goal in **What do you want to work on?** at creation, then the brief in Project settings, General, Project instructions once the project exists. That matches https://code.claude.com/docs/en/claude-projects.md (read December 24, 2026).

## Pre-existing

Still open from round 1, and none is caused by this change:

1. **Repo skills do load in cloud threads now.** `README.md:57`, `docs/moving-from-claude-code.md:16` and `docs/project-guardrails.md:18` say they don't.
2. **Settings can't be changed from the phone app.** `SETUP.md:49` offers it, and the steps after it use Project settings.
3. **Plugins aren't added in Project settings.** `docs/moving-from-claude-code.md:10` and `docs/project-guardrails.md:21` say they are. The docs put them at claude.ai/customize/plugins.
4. **The Library is called the Context tab in the docs.** `README.md:40` and `docs/start-without-git.md:10` say "Library".

## What I checked

- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,786 of 16,000 characters, 5 of 5 headings)`. `git diff --check` is clean.
- Nothing in `scripts/`, `.github/`, the reviewer file, `REVIEW.md` or `AGENTS.md` changed, so the review gate is unaffected. The added lines hold no client name, private repo name, local path or email.
