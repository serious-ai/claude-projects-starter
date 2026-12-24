Verdict: ready
Reviewed: cc0ab4b9ef6df534e4c9ac0de2d17af4134c5f16

Round 2 review of pull request 25, "Add a one-page threat model template", head `cc0ab4b`. It covers only what changed since round 1 (`ac71f3b`).

## Important

None. The three from round 1 are fixed:

1. **Threads are told to read the file.** `AGENTS.md:27` says to read `docs/threat-model.md` before changing code, and `SETUP.md:23` has a project with no build delete that line.
2. **It no longer loosens a privacy or legal duty.** The ask-first line on real people's details and the "places the product doesn't operate in" line are gone. `docs/threat-model.md:3` says the Guardrails in `AGENTS.md` win. Line 38 keeps a law or contract off the list until someone has checked that it doesn't apply yet, with who, when and what would change that, and sends an unchecked one to the owner.
3. **GitHub won't show it as the security policy.** The file is now `docs/threat-model.md`, and line 17 keeps open gaps out of a public repo's copy.

## Nit

1. **Starting from an example drops the pointer.** `SETUP.md:20` and `README.md:84` let someone use a file in `examples/` as their `AGENTS.md`, and none of the nine has the `AGENTS.md:27` line. `SETUP.md:23` says when to delete that line and never says to add it. Add "and make sure `AGENTS.md` points to it" to `SETUP.md:23`.
2. **The pull request description is out of date.** It still names `docs/SECURITY.md` and 5,692 characters. The file is `docs/threat-model.md`, and the check now prints 5,786. The voice linter claim still has no pasted output.

## Pre-existing

None found in the lines this change touches.

## What I checked

- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,786 of 16,000 characters, 5 of 5 headings)`, and all nine `examples/*.md` briefs pass. `git diff --check` is clean.
- `git grep` finds no leftover `SECURITY.md` reference outside `reviews/`.
- The one `AGENTS.md` change is the pointer line. Nothing in `scripts/`, `.github/`, the reviewer file or `REVIEW.md` changed, so the review gate is unaffected.
- The added lines hold no client or prospect name, private repo name, local path or email.
