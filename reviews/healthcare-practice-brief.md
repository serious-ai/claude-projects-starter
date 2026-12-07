Verdict: ready
Reviewed: dd271f7e7008cd442eb52a64f45b0e814029754d

Round 2, December 7, 2026. Round 1 reviewed `6bca8a0` and found two Important issues. This round covers what `dd271f7` changed: 12 lines added and 11 removed in `examples/healthcare-practice-engagement.md`. The branch diff against main is still two files, that example (new, 53 lines) and `README.md` (one line). Nothing in `scripts/`, `.github/`, `.claude/`, `REVIEW.md` or `AGENTS.md` changed, so nothing here changes how the `review` status is reached. The branch is not on the remote and has no pull request, so there was no pasted evidence to compare against.

## Important

None.

Both round 1 findings are fixed. What I checked for each:

1. **Patient data in every thread, local or cloud.** Fixed in all four places.
   - `examples/healthcare-practice-engagement.md:51` now reads "No patient health information in any thread, local or cloud. A local thread still sends what it reads to Anthropic. De-identify first with a tool that is not a thread, and keep raw files in storage the BAA covers." That matches `AGENTS.md:62` and `DEFAULTS.md:34`.
   - `:21` (thread 4, Local) now "Builds and tests on de-identified or synthetic files labeled "Sample data". A person or a non-AI job runs the result on the practice's systems." The thread no longer reads the practice's live systems.
   - `:18` label is now "Local, de-identified files only", and the scrub is "a non-AI de-identifier".
   - `:44` stayed under go-ahead and was widened to "Opening any practice file before the BAA is signed and the insurance it calls for is bound." Round 1 asked for a never in Guardrails. This route works too: `:51` is now an unconditional never for patient data in any thread, so a go-ahead on `:44` can only release files with no patient data in them, and the rule covers contracts and P&Ls as well.

2. **Client records in a cloud thread.** Fixed by option (a), stated in both places. `:19` says "Read only with the practice's written OK naming the AI vendor (see Guardrails)". `:52` says client business records "reach a thread only with the practice's written OK naming the AI vendor, with tax IDs and bank details removed first. This line replaces the kit's default ban on client records for this project, and nothing else does." `SETUP.md:21` tells setup to put a `DEFAULTS.md` line that doesn't fit in front of the person as a question, so a merge of `DEFAULTS.md:34` now meets a brief that says which line wins and how far the exception goes.

## Nit

1. `examples/healthcare-practice-engagement.md:52` and `:19`: a thread can't check the condition as written. Say where the written OK lives and what a thread does when it isn't there, for example "The OK is saved as [`reference/ai-vendor-ok.pdf`]. If it's missing, stop and post Waiting on you." A payer contract can also carry its own confidentiality term that the practice's OK doesn't lift. I did not check any contract for this. One clause would cover it: "and the practice confirms each contract allows it".
2. `examples/healthcare-practice-engagement.md:18`: "the owner's computer" is the one place left from round 1's Nit 3. Lines 10, 24 and 51 are fixed. With `:10` now naming "the physician who owns the practice", a reader can still take `:18` to mean that physician's computer. "my computer" matches the go-ahead heading.
3. `examples/healthcare-practice-engagement.md:21`: the "Why there" cell for thread 4 now says what the thread reads and no longer says why it runs Local. One clause would do, such as "the de-identified files stay on my computer and out of the repo".

Round 1's Nits 1, 2, 4 and 5 landed as described: the engagement descriptor is gone from `:3`, the PHTI line at `:5` reads as a workshop report with "beginning to" and the full URL, `:11` carries bracketed targets, and `:25` allows payer policy sites only and bars portal and clearinghouse logins.

## Pre-existing

None found in the lines this change touches.

## Checks

**Brief check**, run at `dd271f7`:

```
$ python3 scripts/check_brief.py AGENTS.md examples/*.md
AGENTS.md: ok (5,692 of 16,000 characters, 5 of 5 headings)
examples/agency-client-reactivation.md: ok (2,363 of 16,000 characters, 5 of 5 headings)
examples/content-and-podcast.md: ok (2,344 of 16,000 characters, 5 of 5 headings)
examples/healthcare-lead-engine.md: ok (4,093 of 16,000 characters, 5 of 5 headings)
examples/healthcare-practice-engagement.md: ok (5,294 of 16,000 characters, 5 of 5 headings)
examples/real-estate-underwriting.md: ok (2,228 of 16,000 characters, 5 of 5 headings)
examples/recruiting.md: ok (1,984 of 16,000 characters, 5 of 5 headings)
examples/rfp-drafts.md: ok (2,019 of 16,000 characters, 5 of 5 headings)
examples/sop-playbook.md: ok (2,278 of 16,000 characters, 5 of 5 headings)
examples/website-and-search.md: ok (2,183 of 16,000 characters, 5 of 5 headings)
```

Exit code 0.

**Example count.** `ls examples/*.md` gives nine files, so `README.md:84` ("Nine filled briefs") is right.

**The PHTI citation (`:5`)**, checked against the live page fetched December 7, 2026 (HTTP 200, no redirect).

| Brief says | Page says | Result |
|---|---|---|
| The URL in the link | Resolves to a page titled "Administrative AI: Current Use and Potential Impact", filed under Industry Insight | Matches |
| "workshop report" | "In January 2026, PHTI convened senior leaders from health systems, health plans, technology developers, investment firms, and federal agencies". "The workshop focused on two administrative use cases where AI adoption is accelerating: prior authorization and medical billing." | Matches |
| "(April 2026)" | Page metadata gives `datePublished` 2026-04-13. The report PDF sits under `/wp-content/uploads/2026/04/`. The page also shows "Last updated October 15, 2026" | Matches the publication date |
| "provider AI raising billing intensity" | "Provider deployment of AI is increasing billing intensity and inflating medical spending." | Matches |
| "plans beginning to answer with across-the-board downcoding, whose impact isn't yet known" | "Health plans are beginning to respond to AI-driven increases in billing intensity with across-the-board downcoding and other reimbursement reductions, but the impact of these cuts is not yet known." | Matches |
| `:30`, "the payer's own peer test on the practice's E/M level mix" | Plan responses include "comparing submitted E/M levels against peer providers" | Consistent |

**Client identity.** I searched the full branch diff and both commit messages for the client, practice, person, place, payer, vendor and system names held in the project's private memory, and for the figures recorded there. No match. The "primary care group, December 2026" descriptor that round 1 flagged is gone. What is left ("Adapted from a real engagement", a half-day visit, 90 days, an IPA or management company) fits any practice.

**House voice**, on all 53 lines of the example: no em dash, no en dash, no semicolon, no question mark, and neither of the two banned words.

**Review check**, before this file existed: `python3 scripts/check_reviews.py` printed `reviews/healthcare-practice-brief.md: missing. Commit the work, then run the reviewer subagent on this branch.` and exited 1, as expected.

**Reviewer model.** `.claude/agents/reviewer.md` names Opus at high effort. The session that ran this pass reported its model as Fable 5.2. The findings above stand on the cited lines either way.
