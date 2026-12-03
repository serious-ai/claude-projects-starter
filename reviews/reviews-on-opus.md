Verdict: ready
Reviewed: 86fdfac471c435a3b0d79b5699cf8f4937b33bac

Round 1 review of pull request 19, "Run the reviewer on Opus 5.5 instead of Fable", head `86fdfac`, base `8ee8c60` (the current main, confirmed with `gh pr view 19 --json headRefOid,baseRefOid` and `git merge-base`).

## Important

None.

## Nit

1. **The docs name a fixed model version while the setting is a floating alias.** `.claude/agents/reviewer.md:4` sets `model: opus`, an alias that moves to each newer Opus. Five lines name "Opus 5.5": `.claude/agents/reviewer.md:3`, `AGENTS.md:34`, `README.md:79`, `docs/start-without-git.md:17` and `scripts/check_reviews.py:2`. The day the alias moves, those lines go stale with nothing to flag it, and every copy of the starter carries them. Either name only the alias in prose ("Opus at high effort"), or pin the setting to the version the prose names, if the agent frontmatter accepts a full model ID.
2. **One claim in the description has no evidence.** The description says the shared files "carry the same text in the starter and every repo copied from it." Nothing pasted shows a check of any other repo, so under `AGENTS.md:37` it counts as unchecked. It changes nothing that merges here. Either paste the command that compared them or drop the sentence.

## Pre-existing

None found in the lines this change touches.

## What I checked

- **The gate can't reach success any easier.** The only change in `.github/workflows/review.yml` is the pending description text at line 84. The pending match at line 83 reads the script's problem lines, which this change leaves alone, and no step gains a run, import or install from the pull request's checkout. No workflow here names `review-gate` or reads `REVIEW_APP_KEY` other than `review.yml`. In `scripts/check_reviews.py` the only code change is the success text at line 117. The verdict, `Reviewed:` and staleness logic are byte for byte unchanged.
- **The new success text stays inside the status limit.** In a throwaway clone with a ready review committed, `python3 scripts/check_reviews.py` printed `reviews: ok, independent review ready for <head>` and exited 0. Run the way `review.yml` runs it (`REVIEW_ROOT` set, `GITHUB_EVENT_NAME=pull_request_target`, `PR_HEAD_SHA` set), it printed the same 49-character line, well under the 140-character cut at `review.yml:82`. After a later commit touched `README.md`, it printed the "changed since. Re-run the reviewer." line, and the line 83 pattern classed it pending, as before.
- **The description's evidence reproduces.** `python3 scripts/check_brief.py AGENTS.md` printed `AGENTS.md: ok (5,692 of 16,000 characters, 5 of 5 headings)`, and all eight `examples/*.md` briefs also pass. `git grep -n -i fable -- . ':!reviews' ':!out/reviews'` returns nothing, and `reviews/README.md` has no hit either. Only past review files still say Fable, which is history.
- **The description's note about this pull request's own status is right.** Main's `scripts/check_reviews.py` still prints "Fable review ready" (line 117) and main's `review.yml` still says "Waiting for a Fable review" (line 84). The one status on `86fdfac` is `review`, pending, "Waiting for a Fable review of 86fdfac", because `pull_request_target` runs main's copy.
- **Nothing outside the diff matched on the old wording.** The required check name stays `review`, and no file other than past reviews reads the status description text.
- **The reviewer's frontmatter is still well formed.** The new description value holds no colon followed by a space, so it stays one plain YAML scalar. `effort: high` and the body are unchanged.
