# Healthcare practice engagement brief

Example brief for an AI engagement inside a medical practice: billing, prior authorization, the phones or the front desk. Adapted from a real engagement. Swap in your own practice, systems and owner.

The stance behind it: AI on both sides of a claim can raise costs for everyone, practices, plans and patients alike. A Peterson Health Technology Institute workshop report (April 2026) describes provider AI raising billing intensity and plans beginning to answer with across-the-board downcoding, whose impact isn't yet known ([PHTI, "Administrative AI: Current Use and Potential Impact"](https://www.phti.org/research-insight/administrative-ai-current-use-and-potential-impact/), read December 7, 2026). So this brief aims at billing a payer can't argue with, not at more revenue per visit.

## Who it's for

- Goal: [the practice] gets paid right the first time on [the workflow, e.g. office visits or prior authorizations], measured in its own records.
- For: [the physician who owns the practice, and the staff member who owns the change, named by role].
- Working means: first-pass paid rate up [5] points and prior-auth rounds per approval down [one third] within one quarter, against a baseline taken from [last month's remittance files and portal history] before anything changes.
- Proved wrong if: first-pass paid rate hasn't moved after one quarter of a changed workflow, or most of the gain turns out to be clinical review that has to stay with people.

## Where the work happens

| # | Thread | Runs | Why there |
|---|---|---|---|
| 1 | Baseline from exhaust | Local, de-identified files only | Remittance files and portal exports carry patient data, so a non-AI de-identifier on the owner's computer scrubs them before any thread reads them |
| 2 | Contracts and the books | Cloud | Payer contracts and monthly P&Ls carry no patient data. Read only with the practice's written OK naming the AI vendor (see Guardrails) |
| 3 | Site visit plan | Cloud | A half day on site to observe. Everything that can be done offsite starts before it |
| 4 | The fix and its counter | Local | Builds and tests on de-identified or synthetic files labeled "Sample data". A person or a non-AI job runs the result on the practice's systems |

- The visit is a half day. The engagement is 90 days, and a named person inside the practice owns the change from day one. A tool that is installed and left behind is the failure this brief exists to prevent.
- Every change ships with its own counter: each automation logs whether it ran, skipped or failed, and a short weekly scorecard goes to the practice. A missing week is itself the alert.
- Network access: Limited, plus the payer policy sites the threads need, named in the environment. No thread logs in to a clearinghouse or payer portal.

## How a thread checks its own work

- Numbers come from the systems' own exhaust, never from staff updates: 835 remittance files, 277CA claim acknowledgments, scheduled reports from the practice system, phone call records, and the monthly books. Staff answer one question at 30 and 90 days: what recurring work now runs without you.
- Accurate both ways. Any coding check flags over-coding as well as under-coding, and runs the payer's own peer test on the practice's E/M level mix before a change goes live. A claim already paid that the note doesn't support goes to the practice, its billing company and its counsel, never straight to a payer.
- Paste into the pull request: the commands run, their output, the baseline window and the row counts.
- The reviewer subagent reviews every pull request before it's called done.

## When something is missing

- Stop at the gap and post it as Waiting on you, with the exact file, report or decision and a one-line ask.
- Use what the practice already sent before asking for more, and ask for nothing that makes extra work for its staff. A report the practice system can schedule beats a tally sheet.
- A number the exhaust can't give stays "unknown" until the site visit.

## What needs my go-ahead

- Every email and message to the practice. Threads write drafts only.
- Any contact with a payer, an IPA or a management company that pays the practice. Never serve a group and a practice it pays without both knowing.
- Opening any practice file before the BAA is signed and the insurance it calls for is bound.
- Merging to main and any change to this brief.

## Guardrails

- Lead with fewer denials, fewer prior-auth rounds and faster payment. Never lead with more revenue per visit.
- Risk-adjustment (HCC) coding is a caveat, not a ban. Lead with accuracy: check whether the diagnosis codes hold up against the note, in both directions, before any work that adds codes. Be aware that adding codes sits close to federal enforcement: Kaiser Permanente affiliates paid $556 million to resolve allegations of invalid Medicare Advantage diagnosis codes, with no determination of liability ([Justice Department, January 14, 2026](https://www.justice.gov/opa/pr/kaiser-permanente-affiliates-pay-556m-resolve-false-claims-act-allegations), read December 28, 2026).
- Hours saved are capacity for work already waiting, never a cut in staff.
- No patient health information in any thread, local or cloud. A local thread still sends what it reads to Anthropic. De-identify first with a tool that is not a thread, and keep raw files in storage the BAA covers.
- Client business records (payer contracts, P&Ls) reach a thread only with the practice's written OK naming the AI vendor, with tax IDs and bank details removed first. This line replaces the kit's default ban on client records for this project, and nothing else does.
- Every claim about a payer rule, a law or a program rests on the primary text read that day, cited inline with its date.
