Verdict: ready
Reviewed: 5c545daa9d99f166bbf9139fbadc02e166e5167f

Round 1, December 28, 2026. The diff is one file, `examples/healthcare-practice-engagement.md`: one Guardrails line replaced by two. Nothing in `scripts/`, `.github/`, `.claude/`, `REVIEW.md` or `AGENTS.md` changes, so how the `review` status is reached is unaffected.

## Important

None.

## Nit

1. `examples/healthcare-practice-engagement.md:50`: "affiliates paid $556 million". The release's headline says "Pay", but its body says they "have agreed to pay $556 million". "Agreed to pay" matches the source exactly.

## Pre-existing

None found in the lines this change touches.

## What I checked

- **The ask.** `:50` turns risk adjustment from "never pitch" into "a caveat, not a ban", leads with accuracy and says what to be aware of first. `:49` changes "Never pitch more revenue per visit" to "Never lead with", which also removes a ban, and the pull request says so. Everything else in the brief is unchanged.
- **The rest of the stance still agrees.** `:5` aims at "billing a payer can't argue with, not at more revenue per visit", which fits "never lead with". `:30` ("Accurate both ways", over-coding flagged as well as under-coding) fits "in both directions". No other file outside `reviews/` mentions risk adjustment, HCC or revenue per visit.
- **The Justice Department claim.** I opened the linked release (HTTP 200). It is dated Wednesday, January 14, 2026, and says the affiliates "have agreed to pay $556 million to resolve allegations that they violated the False Claims Act by submitting invalid diagnosis codes for their Medicare Advantage Plan enrollees in order to receive higher payments from the government". It also says "there has been no determination of liability". The amount, date, program and liability wording hold. The alleged conduct was adding diagnosis codes to records after the visit, so it supports the warning about adding codes. "Sits close to federal enforcement" is the brief's own reading, and a fair one.
- **Public repo.** The added lines name no client, practice, investor firm, person or patient data. Kaiser Permanente appears only as the subject of a public government release.
- `python3 scripts/check_brief.py` on this example printed `ok (5,819 of 16,000 characters, 5 of 5 headings)`, matching the pull request. `AGENTS.md` and the other eight examples also pass. `git diff --check` is clean.
- On GitHub, `check` and `review-gate` passed on this commit, and `review` is pending on this file.
