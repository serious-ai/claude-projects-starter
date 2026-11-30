#!/usr/bin/env python3
"""Every piece of finished work needs a Fable review that says it's ready.

The `reviewer` subagent (.claude/agents/reviewer.md) writes the review. This check holds it,
in two shapes, each on only when its folder exists:

- Outputs (`out/` exists): every out/*.md other than README.md needs out/reviews/<name>
  whose first line is "Verdict: ready".
- Pull requests (`reviews/` exists): the branch needs reviews/<branch>.md whose first line is
  "Verdict: ready" and which names the commit it reviewed on a "Reviewed: <sha>" line. Only
  files under reviews/ may change after that commit, so a review can't go stale. In GitHub
  this runs on pull requests only (set PR_HEAD_SHA to the pull request's head commit). Run
  locally, it checks the current branch. The main branch is skipped.

Run: python3 scripts/check_reviews.py
"""
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
problems = []


def git(*args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def first_lines(path):
    return path.read_text(encoding="utf-8").splitlines()


out = root / "out"
if out.is_dir():
    for f in sorted(out.glob("*.md")):
        if f.name == "README.md":
            continue
        review = out / "reviews" / f.name
        if not review.is_file():
            problems.append(f"out/{f.name}: no review. Run the reviewer subagent on it.")
        elif first_lines(review)[:1] != ["Verdict: ready"]:
            problems.append(f"out/{f.name}: review is not 'Verdict: ready'. Fix the Important findings and re-run the reviewer.")

if (root / "reviews").is_dir():
    in_ci = bool(os.environ.get("GITHUB_ACTIONS"))
    if in_ci:
        branch = os.environ.get("GITHUB_HEAD_REF", "") if os.environ.get("GITHUB_EVENT_NAME") == "pull_request" else ""
    else:
        branch = git("rev-parse", "--abbrev-ref", "HEAD") or ""
    if branch and branch not in ("main", "master", "HEAD"):
        review = root / "reviews" / f"{branch}.md"
        if not review.is_file():
            problems.append(f"reviews/{branch}.md: missing. Commit the work, then run the reviewer subagent on this branch.")
        else:
            lines = first_lines(review)
            reviewed = next((l.split(":", 1)[1].strip() for l in lines if l.startswith("Reviewed:")), "")
            head = os.environ.get("PR_HEAD_SHA") or git("rev-parse", "HEAD")
            if lines[:1] != ["Verdict: ready"]:
                problems.append(f"reviews/{branch}.md: not 'Verdict: ready'. Fix the Important findings and re-run the reviewer.")
            elif not reviewed or git("cat-file", "-e", f"{reviewed}^{{commit}}") is None:
                problems.append(f"reviews/{branch}.md: no 'Reviewed: <sha>' line naming a commit on this branch.")
            else:
                changed = [p for p in (git("diff", "--name-only", reviewed, head) or "").splitlines() if p]
                stale = [p for p in changed if not p.startswith("reviews/")]
                if stale:
                    problems.append(f"reviews/{branch}.md: reviewed {reviewed[:7]}, but {', '.join(stale[:5])} changed since. Re-run the reviewer.")

print("\n".join(problems) or "reviews: ok, every piece of work has a ready Fable review")
sys.exit(1 if problems else 0)
