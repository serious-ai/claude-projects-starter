# Claude Projects starter

A one-file starting point for your first Claude Project. Fill in `AGENTS.md`, connect it to a project, and send the first message below.

Built for the UCL Live lunch and learn on Claude's Projects beta, Friday, November 20, 2026, in Austin.

## Fastest start: paste one line into Claude Code

Open Claude Code (the desktop app's Code tab, the terminal, or claude.ai/code) and paste:

> Set me up with a Claude Project using https://github.com/serious-ai/claude-projects-starter. Follow its SETUP.md.

Claude asks you the five questions one at a time, writes your brief, makes a private copy of this repo in your GitHub if you want one, and tells you exactly what to paste into Projects. `SETUP.md` is the script it follows. The paths below do the same thing by hand.

## What Projects is

Projects is a feature of Claude Code (web, desktop and phone apps, left sidebar) where you talk to one main conversation, the coordinator, and give it a goal. The coordinator starts workers, called threads, for each piece of the work, runs them side by side, and tells you what's ready for your review. Every thread starts from the same project instructions, up to 16,000 characters, and that is what `AGENTS.md` in this repo holds.

The Projects folders in the Claude chat app (a set of files plus custom instructions) are a separate, older feature. Projects is in public beta on the Pro, Max, Ultra, Team and Enterprise plans. Pro, Max and Ultra users without it join the waitlist at https://claude.com/form/projects. Team organizations get it on by default from December 9, 2026, and on Enterprise an Owner turns it on. Organizations set up for HIPAA, zero data retention or customer-managed keys can't use it.

## Is it a project?

Go down the table. The first yes decides.

| If the work... | Use |
|---|---|
| fits in one conversation | a regular chat or session |
| is one job on a schedule, no back and forth | a scheduled task |
| is a goal that keeps producing tasks | a project |

Cloud or laptop doesn't decide it. A project's threads can run in the cloud, on your own computer, or a mix.

## Pick your path

### Path 1: No Git, no code

1. Open `AGENTS.md` in this repo (or one of the files in `examples/`) and copy the text.
2. Fill in the brackets with your own goal, folders and rules.
3. Paste it into whichever you have today: a Claude chat Project's custom instructions, a Claude Cowork project, or a Claude Project's instructions (Project settings, General, Project instructions).
4. Upload the files the work needs (a folder of SOPs, proposals or client notes). Threads hand back files in the project's Library.

Read `docs/start-without-git.md` first. It covers connectors, which reach every thread.

### Path 2: GitHub

1. Click **Use this template** at the top of this page and create a private repo from it.
2. Edit `AGENTS.md` in your new repo. Replace every bracket with your own lines, or start from the closest file in `examples/`.
3. Install the Claude GitHub App on that repo: https://github.com/apps/claude/installations/new
4. In Claude Code, create a project, write a one-line goal in **What do you want to work on?** (an outcome, a number and a date, like you'd hand a capable hire for a quarter), and point it at the repo. You can add or change the goal later in Project settings, Memory, **Initial goal**.
5. Check thread model and effort in Project settings, General, and set them on purpose. In Project settings, Environment, set **Cloud environment** to one made for this project alone, named after it, so no other project's keys or setup reach its threads (`SETUP.md`, section 4, step 3, has the clicks).
6. Require the review. After your first pull request runs, open Settings, Branches, add a rule for `main`, tick **Require status checks to pass before merging**, pick `review` and set its source to GitHub Actions, so nobody can post it by hand. A workflow on any branch can still post it as GitHub Actions. To close that, give the review its own GitHub App, following the numbered steps at the top of `.github/workflows/review.yml`, and set `review`'s source to that App. Your new repo starts without this, so until you add it the review check reports and holds nothing. If the repo is public, do one thing before that first pull request: allow `pull_request_target` for `review.yml` with the command at the top of that file. GitHub blocks it in public repos by default, and without it the check never runs. GitHub Free can't protect a private repo's branches, so on Free the check stays advisory until the repo goes public or moves to a paid plan (Pro for a personal account, Team for an organization).

The included check (`scripts/check_brief.py`) runs on every pull request and every push to main, and fails if `AGENTS.md` loses one of its five headings or grows past 16,000 characters.

### Path 3: Already on Claude Code

Your setup carries over in part. Cloud threads load the repo's root `CLAUDE.md`, `.claude/CLAUDE.md` and `.claude/rules/`. They leave behind hooks (even ones committed to the repo), permission rules, repo skills, `.mcp.json` servers, settings and subfolder `CLAUDE.md` files. Local threads keep your hooks but start without the project memory.

- Move every rule that must hold into `AGENTS.md` (this repo's `CLAUDE.md` just points there).
- Turn each hook into a GitHub check on every pull request, or run that step as a local thread. Enforce the rest outside Claude: branch protection, connectors switched off, secrets left out of the environment.
- Use `/send-to-project` to move a running local session into a project.

Details in `docs/moving-from-claude-code.md`, and the full checklist of guardrails that hold in `docs/project-guardrails.md`.

## The first message to send

Paste this into the project conversation once it's created:

> Propose the threads you'd start for this goal and wait for my go-ahead. At most two at a time. Only post when something finishes or is blocked.

Then send one small real task (about a 20-minute job). Open the thread when it finishes, read what it assumed and what it couldn't reach, and fix that gap in `AGENTS.md` before you send more.

## What's in here

| File | What it's for |
|---|---|
| `AGENTS.md` | The brief every thread reads first. The one file you fill in. |
| `REVIEW.md` | What the reviewer checks: what failure looks like, severity, what to skip, the evidence bar, a three-round cap. |
| `.claude/agents/reviewer.md` | The reviewer: an Opus 5.6 subagent each thread runs on its own finished work, so you never start a reviewer thread by hand. |
| `reviews/` | One verdict per branch, written by the reviewer. |
| `DEFAULTS.md` | The rules you want in every project, written once. Setup merges them into each new brief. |
| `SETUP.md` | The script Claude follows when you paste this repo's link and ask it to set you up. |
| `CLAUDE.md` | Points Claude Code at `AGENTS.md`. |
| `examples/` | Nine filled briefs, one per business goal. Copy the closest one over `AGENTS.md`. |
| `docs/` | Guardrails that hold in a project, moving from Claude Code, starting with documents only, and a one-page threat model to copy into anything you build. |
| `.github/pull_request_template.md` | What every thread's change has to show: evidence, deletions, decisions for you. |
| `scripts/check_brief.py` | Holds the brief's shape. Run `python3 scripts/check_brief.py` or pass a path. |
| `scripts/check_reviews.py` | Holds every pull request into main from a branch in this repo, whatever the branch is called, until its review says `Verdict: ready` and nothing has changed since. The workflow posts the result as the `review` commit status: pending while the review is missing, out of date or says changes needed mid-loop, failure only when a person has to act: round three's "owner decides" verdict with no fix after it, a review with no verdict or one that names a commit a force-push dropped, or a deleted `reviews/` folder. It blocks a merge only once you require `review` in branch protection (step 6 of Path 2). |

## Links

- Projects docs: https://code.claude.com/docs/en/claude-projects
- Projects waitlist: https://claude.com/form/projects
- Damon Bodine's Claude Projects starter kit (brief builder, prompts, week-one plan): https://claude.ai/artifact/CvRk5oyLfDKKMngWFytFXi

## Credits

Built by Chris Duff, MD, Serious AI (https://seriousai.partners).

The five questions, the "is it a project?" test and the first message come from Damon Bodine's Claude Projects workshop for Claude Community Austin at Capital Factory, November 12, 2026, and his starter kit linked above. Damon is a Claude Code Ambassador in Austin and runs the software agency Clear Road Labs. This repo is a community resource, not an official Anthropic one. Where it disagrees with the Projects docs, the docs win.

## License

Code (`scripts/`, `.github/`) is Apache-2.0, see `LICENSE`. Docs and briefs (every `.md` file) are CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
