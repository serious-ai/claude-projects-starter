# What this protects, and from whom

A template. Copy it into any repo that holds a build, replace every [bracket], and delete the rows that don't fit. Claude reads it to decide how careful a change needs to be, so the list of what isn't worth guarding matters as much as the list of what is. Without it, Claude guesses, and it often guesses too strict. Keep it to one page. The Guardrails in `AGENTS.md` win wherever the two disagree.

Owner: [name]. Last checked against the code: [November 20, 2026].

## What matters most

Three at most, in order. Take them from what the owner or client said, with the date, and mark anything you added yourself as your recommendation.

1. [A client's tax records staying inside the firm (owner, November 3, 2026).]
2. [One team's clients staying out of another team's view.]
3. [Who can act as whom.]

## Who we plan for

Real people first. "What stops it" names a file, a setting or a test. If nothing does yet, write "nothing yet." In a public repo, keep those open gaps out of this file and somewhere private.

| Who | What they might try | What stops it |
| --- | --- | --- |
| [A curious signed-in user] | [Opening a record that isn't theirs by changing the address] | [`src/access.ts`, tested in `test/access.test.ts`] |
| [Someone with a stolen password] | [Signing in from a new device] | [Two-step sign-in, set in the identity provider] |
| [Text inside a document or email the AI reads] | [Telling the AI to send data somewhere] | [The AI has no send tool, and a person approves every message] |

## Never do these without asking the owner

- [Loosen a sign-in or access rule, or skip its test to get a change through.]
- [Send data to a service that isn't already on the approved list.]

## Not worth guarding today

Effort here slows the work and protects nobody yet. Each line says what would change the answer.

- [The made-up people in the test data. Changes when the first real record goes in.]
- [The shared sign-in on the demo. Changes when the demo holds anything real.]
- [Large attacks on a preview site. Changes at launch.]

A law, a contract term or a signed agreement goes here only after someone has checked that it doesn't apply yet, with who checked, the date, and what would make it apply. If nobody has checked, it goes to the owner as a question.

## Before the first real user

This list changes the answers above. Reread the whole file the day any of it happens.

- [Two-step sign-in is on for everyone who can see more than their own records.]
- [A backup has been restored once as a test.]
- [Someone is alerted when a scheduled job fails.]
- [The privacy notice and contracts, a BAA included, are in place for the data it will hold.]
