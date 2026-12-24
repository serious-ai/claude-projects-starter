Verdict: changes needed
Reviewed: ac71f3bbf2a9c1b3ae84a1fc0bff2c964e5fcdf9

Round 1 review of pull request 25, "Add a one-page threat model template", head `ac71f3b`, base `origin/main`.

## Important

1. **No thread is told to read the file.** `docs/SECURITY.md:3` says "Claude reads it to decide how careful a change needs to be," and `SETUP.md:23` says "It keeps threads careful about the right things." The only mentions outside the file itself are `README.md:85` and `SETUP.md:23`. Threads start from `AGENTS.md` (`CLAUDE.md` imports only that), the reviewer reads `AGENTS.md` and `REVIEW.md`, and none of those names it. A filled-in copy has no effect unless a thread happens to open it. Fix: add one bracketed line to `AGENTS.md`, such as "[Before changing sign-in, access, data or anything public, read `docs/<file>`. Delete this line if nothing is being built.]"
2. **Two lines can loosen a privacy or legal duty.**
   - `docs/SECURITY.md:27` lists putting a real person's details in the repo, test data or a preview under "Never do these without asking the owner," so a yes from the owner allows it. `AGENTS.md:62` bans PHI, client records and client-identifiable data in any thread, with no exception. A thread holding both files can take the looser one.
   - `docs/SECURITY.md:38` offers "Rules from places the product doesn't operate in. Changes with the first customer there" as not worth guarding. The trigger is wrong for privacy law. GDPR Article 3(2) (https://gdpr-info.eu/art-3-gdpr/, read December 23, 2026) covers a business outside the EU that offers goods or services to people there, "irrespective of whether a payment" is required, or that monitors their behavior there. That can start before any customer. Line 40 excludes laws that "already apply," but a first-time user is the person least able to tell which those are.

   Fix: delete line 38. Extend line 40 to say that nothing in this file loosens the Guardrails in `AGENTS.md`, and that a rule nobody has checked stays off the list and goes to the owner as a question.
3. **The filename makes it GitHub's public security policy.** GitHub treats a `SECURITY.md` in `.github/`, the root or `docs/` as the repo's security policy, the page that tells people how to report a vulnerability (https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file, read December 23, 2026). This repo is public and has no policy today (`isSecurityPolicyEnabled` is false), so merging would show this bracketed template as its policy. In an adopter's public repo, the same page would show every "nothing yet" gap (`docs/SECURITY.md:17`) and give no way to report a problem. Fix: rename it, for example `docs/threat-model.md`, update `README.md:85` and `SETUP.md:23`, and add a line saying a public repo shouldn't list open gaps.

## Nit

1. **The setup step comes before the copy exists.** `SETUP.md:23` says to fill in the file, or delete it "from their copy," in section 2. With GitHub, the copy is made in section 3, whose step 3 writes only the brief. Without GitHub, only `AGENTS.md` is saved, so there is nothing to delete and a builder's answers have nowhere to go. A no-build user on the GitHub path can end up keeping the unfilled template. Move the fill-or-delete instruction to section 3, and say where the file goes without GitHub.
2. **Someone following the README by hand misses it.** Path 2 in `README.md` says to edit `AGENTS.md` and never mentions this file, so the unfilled template stays in their repo.
3. **The launch list has no legal or privacy line.** `docs/SECURITY.md:42-48` covers sign-in, backups and alerts. Add one such as "[Privacy notice, contracts and any BAA are in place for the data it will hold.]"
4. **One piece of evidence isn't pasted.** The description says the voice linter reports 0 errors but shows no command or output, which `AGENTS.md` counts as unchecked.

## Pre-existing

None found in the lines this change touches.

## What I checked

- `python3 scripts/check_brief.py` printed `AGENTS.md: ok (5,692 of 16,000 characters, 5 of 5 headings)`, matching the description. All nine `examples/*.md` briefs pass. `git diff --check` is clean.
- The change touches `README.md`, `SETUP.md` and `docs/SECURITY.md` only. Nothing in `scripts/`, `.github/`, the reviewer file, `REVIEW.md` or `AGENTS.md` changed, so the review gate is unaffected.
- The added lines hold no client or prospect name, private repo name, local path or email. The filled-in examples are generic and bracketed.
