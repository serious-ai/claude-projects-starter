# Your standing defaults

The rules you want in every project, written once. When you set up a new project, Claude merges these into its `AGENTS.md` before any thread starts, so you stop retyping the same guardrails and no project starts without them. Keep this file in your own copy of the starter, replace each line in [brackets] with your own, and delete what doesn't apply to you.

Added November 23, 2026, after we started briefing every new project from this kit on day one.

## Who it's for

- Every goal names what would prove it wrong: [the number or result that would show the goal was the wrong one].

## Where the work happens

- [The page, doc or folder] is the source of truth for each project. Log every change and every result there.
- Anything that drafts what a person will receive runs as a thread on your own computer, where your hooks and checks run. Research on public data can run in the cloud.
- Every project gets its own cloud environment, named after the project, holding only that project's environment variables, network secrets and setup script. Never point two projects at one environment: everything in it reaches every thread that runs there. A new environment starts at Limited network access. Choose Full on purpose while you don't yet know which sites threads will call, and tighten it to Limited plus named domains once you do. (Added December 2, 2026, after one shared environment carried a project's keys and setup script into unrelated projects.)

## How a thread checks its own work

- Every claim traces to a source, a URL and the date read, on the same line.
- A repo the project creates or changes runs its tests in a GitHub check on every pull request, and a pull request merges once that check passes. Your personal CLAUDE.md stays on your computer and never reaches a cloud thread, and a GitHub check runs wherever the thread ran.

## When something is missing

- Find facts before asking: your files, your notes, your mail, the web. Ask only what is yours to decide.
- Questions to you come numbered, each with the recommended answer under it.

## What needs my go-ahead

- Every email, post and publish. Threads write drafts only.
- [Anyone the project should not contact yet, and until when.]

## Guardrails

- No patient health information or client records in any thread, local or cloud. A local thread still sends what it reads to Anthropic.
- A rule that has to hold every time (a banned word, a format, a file location) becomes a check, not another line of instructions.
- Anything a client or you will read opens with one screen of plain bullets (what it means, what to do, who each person is), then the detail and sources. It's built on your brand kit, never a tool's default styles. Keep the rule in a plugin, where every project gets it. (Added December 3, 2026, after a project shipped a client document in default Word styles.)
- Your routine list is only for what needs you. Threads never schedule a reminder or routine for their own follow-ups (CI, a review, a merge date, a check-in). They track those with pull request notifications, thread messages and a dated note in project memory. A routine you ask for ends its run silently unless something needs you.
