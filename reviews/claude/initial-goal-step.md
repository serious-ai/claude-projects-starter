Verdict: ready
Reviewed: f5613985514d83a643c22ab0c5be72dbb41d6ac4

Round 3 review of branch `claude/initial-goal-step`, "Add the project goal line to setup and fix the instructions path". It covers only the merge of main (`14af84a`, pull request 27) into the branch since round 2 (`d9e28a7`).

## Important

None.

## Nit

None.

## Pre-existing

The four from round 2 are still open (repo skills, the phone app, plugins, the Library name), and nothing here touches them. One is new, because the docs changed after round 2:

1. **The Projects docs no longer mention a waitlist.** `README.md:19`, `README.md:93` and `SETUP.md:49` send Pro, Max and Ultra users to https://claude.com/form/projects. The docs, read again on December 28, 2026, now say Anthropic might not have turned Projects on for the account, and give no form.

## What I checked

- **The conflict kept both sides.** `SETUP.md:9` asks for "the number and date that say it worked" (this branch) and "where that number stands today, with where they read it" (pull request 27). The phrase it drops, "how they'd know it's working", is covered by the number and date.
- **Nothing else came in.** `git show --remerge-diff HEAD` shows that one line and nothing more. `AGENTS.md`, `examples/rfp-drafts.md` and `reviews/working-means-baseline.md` match main, and `README.md` and `docs/start-without-git.md` match the branch as reviewed in round 2.
- **The goal line still reads right.** `SETUP.md:26` takes the outcome, number and date from question 1. Today's number belongs in the brief's Working means line (`AGENTS.md:9` and `AGENTS.md:13`), so the two don't compete.
- **The docs still agree.** On December 28, 2026 they give the same goal field, Initial goal under Memory, and Project instructions under General.
- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,921 of 16,000 characters, 5 of 5 headings)`, and all nine `examples/*.md` briefs pass. `git diff --check` is clean and no conflict markers remain.
- Against main, nothing in `scripts/`, `.github/`, the reviewer file, `REVIEW.md` or `AGENTS.md` changes, so the review gate is unaffected.
