Verdict: ready
Reviewed: d2a0794ec8551747d0c8b744c19b917dbfe5db13

Round 1, December 2, 2026. This covers `git diff origin/main...HEAD` (one commit, seven files, 8 lines added and 8 removed) and the description of pull request 7 as it stood at 17:44 UTC.

No Important findings. Four Nits and one Pre-existing pattern follow. The Pre-existing pattern is the one to read before merging: three lines this change didn't touch still point private files at local threads.

## How this was checked

- **Gate files first.** The diff touches `AGENTS.md`, so that change was read before the rest. It rewrites the data guardrail at `AGENTS.md:61` and leaves the review lines at `AGENTS.md:33` and `AGENTS.md:63` as they were. Nothing under `scripts/`, `.github/` or `.claude/` changed, and `REVIEW.md` is unchanged. Nothing in the diff lets the `review` status reach success without a ready review.
- **Sources, each opened on December 2, 2026.** The Team and Enterprise article (dated November 30, 2026), the Projects docs page, the data usage page and the legal and compliance page that the description cites, plus the Remote Control docs page (https://code.claude.com/docs/en/remote-control), which the description doesn't cite and which carries the most direct support for the local-thread claim.
- **Locally.** `python3 scripts/check_brief.py AGENTS.md examples/*.md` printed nine `ok` lines, with `AGENTS.md` at 5,440 of 16,000 characters and 5 of 5 headings. That matches the description. The added lines hold no em dash and no semicolon.
- **Live.** `gh pr checks 7` reported no checks, and `gh run list --branch projects-plans-and-local-threads` was empty at 17:44 UTC, six minutes after the pull request opened at 17:37:59 UTC. The head commit had no `review` status. Pull request 6 opened at 16:56:42 UTC on December 1, 2026 and its first run started at 16:56:47 UTC, so a gap this long is new. This is an observation about the run, not a finding on the diff. The push that commits this file should start one. If it doesn't, look at the Actions tab before merging.

## Claims checked

| Claim | Where | Source | Result |
|---|---|---|---|
| Public beta on Pro, Max, Ultra, Team and Enterprise | `README.md:19` | Projects docs, opening note | Holds, and the description's quote is word for word |
| Pro, Max and Ultra users without it join the waitlist | `README.md:19`, `SETUP.md:47` | Projects docs, opening note | Holds |
| Team and Enterprise users ask an Owner | `SETUP.md:47` | Projects docs, opening note and "Turn Projects on for your organization" | Holds, see Nit 2 on "workspace" |
| Team on by default from December 9, 2026 | `README.md:19` | Article, the Owner settings paragraph | Holds in substance, see Nit 1 |
| On Enterprise an Owner turns it on | `README.md:19` | Article, same paragraph | Holds |
| HIPAA, zero data retention and customer-managed keys can't use it | `README.md:19`, `docs/start-without-git.md:35` | Article and Projects docs, "Organization and seat requirements" | Holds, see Nit 1 on the shorter list |
| Pro, Max and Ultra sit under Consumer Terms, Team and Enterprise under Commercial Terms | `docs/start-without-git.md:35` | Legal and compliance, "License" | Holds |
| A local thread connects through Remote Control | `docs/project-guardrails.md:82` | Projects docs, "Run a thread on your own computer" | Holds, and the description's quote is word for word |
| A local thread still sends what it reads to Anthropic | `AGENTS.md:61`, `DEFAULTS.md:33`, `docs/project-guardrails.md:82`, `docs/start-without-git.md:35` | Data usage, "Local Claude Code: Data flow and dependencies", and Remote Control, "Connection and security" | Holds. Local Claude Code sends every prompt and model output over the network. While Remote Control is connected the transcript, tool activity included, is stored on Anthropic's servers |
| The BAA doesn't cover cloud sessions or Remote Control | `docs/project-guardrails.md:82`, `docs/start-without-git.md:35` | Legal and compliance, "Healthcare compliance (BAA)" | Holds. The source scopes the sentence to the HIPAA configuration. This wording was on main before this change |
| The BAA doesn't cover project threads, local or cloud | `SETUP.md:60` | Three pages, chained below | Holds |

The `SETUP.md:60` chain, since it is the one new absolute claim. The legal page gives the BAA two routes into Claude Code: the HIPAA configuration and Zero Data Retention. Under the HIPAA configuration, cloud sessions and Remote Control aren't covered, and a project thread is one or the other. Under Zero Data Retention, the Projects docs list the organization as unable to use Projects, and the Remote Control page says it can't enable Remote Control. Neither route reaches a project thread. The description cites only the first half of this chain.

## Important

None.

## Nit

1. **`README.md:19`, the Team sentence and the list after it.** The article's sentence is narrower than "Team organizations get it on by default from December 9, 2026". It covers eligible Team organizations, says projects "start turning on by default December 9", and lets an Owner choose Keep disabled. The article prints no year, so 2026 comes from its November 30, 2026 date, which is a fair reading. The next README sentence lists three kinds of organization that can't use Projects. Both sources say "including" and add some custom data retention settings, and the article adds access through a third-party provider such as Amazon Bedrock. A reader on one of those setups is told nothing.
2. **`SETUP.md:47`, "workspace Owner".** The Projects docs page never uses the word "workspace" (a search of the page finds none), and the Owner lines in the docs and the article both point to the organization's settings. "Their organization's Owner" matches the sources.
3. **`docs/project-guardrails.md:3`, the page's own date.** The page says it was checked against the Projects docs on November 19, 2026. Line 82 now rests on a December 2, 2026 read, so the stamp undersells one line and oversells nothing else. Add the new date to line 3 or to line 82.
4. **The pull request description.**
   - "The 'consumer plans' framing in four places." The words "consumer plans" were on main in three lines: `SETUP.md:60`, `docs/project-guardrails.md:82` and `docs/start-without-git.md:35`. On main, `README.md:19` named Pro, Max and Ultra with a waitlist and `SETUP.md:47` named only the waitlist. Neither used the phrase, so "What changed" item 1 misnames what those two lines dropped.
   - The data usage quote closes with a period where the source sentence runs on to say the data is encrypted in transit.
   - The evidence for "still sends what it reads" would be stronger with the Remote Control page, and the `SETUP.md:60` claim needs the Zero Data Retention half of the chain above.

## Pre-existing

1. **Three lines still send private files to a local thread.** None is in this diff. Main's `docs/project-guardrails.md:82` already kept this data out of every project thread, and main's `SETUP.md:60` already said the BAA doesn't cover project threads, so this change sharpened the tension without creating it. It is one pattern:
   - `docs/project-guardrails.md:8` says "Local is for anything private". Section 8 of the same page now says a local thread still sends what it reads to Anthropic.
   - `SETUP.md:11` has Claude ask which parts need the person's own computer and offers "private files" as the first reason. Someone holding client records answers "those", Claude writes them into "Where the work happens" as a local thread, and the Guardrails section of the same brief then bans them from every thread.
   - `examples/healthcare-lead-engine.md:18` gives the reason thread 3 runs locally as "a practice's files never leave the computer". Lines 8 and 31 of that file show this is the free tool's own promise (it runs on the practice's files and its build fails on any network request), and line 51 keeps patient data out of the project. As a "Why there" for a thread, though, it reads as local meaning nothing leaves, which is the reading this pull request set out to remove.

   "Private" is wider than patient or client data, and a local thread is still the right home for files that exist only on one computer. The fix is a few words in each place that give access as the reason and drop privacy. A follow-up pull request is enough.
