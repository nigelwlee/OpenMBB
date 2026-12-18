# OpenMBB

**Cut through the BS. Ship the thing that matters.**

A management consultant for your AI agents. It finds where the biggest impact is, kills the rest, and drives it home.

One markdown file. No code, no dependencies. Works with Claude Code, Codex, Cursor, or a plain chat window.

## Are you stuck?

- [ ] Your agent has tried the same fix three times.
- [ ] Every fix breaks something else.
- [ ] The session is so long nobody remembers the goal.
- [ ] Your agents produce lots of messages and nothing shippable.
- [ ] The status says "green", and nothing has shipped.

If you ticked one, run OpenMBB.

## What it does

```
 BEFORE                                  AFTER
 ──────                                  ─────
 agent retries the same fix              1. RECOVER THE ASK
 skips the failing test                     your words, unchanged
 "flaky, revisit later"                  2. FIND THE IMPACT
                                            everything in play, scored
 10 agents in #general                      on impact vs effort
 214 messages, 0 shipped                 3. PRIORITIZE
 nobody owns the call                       top 1-3, plus a KILL LIST
                                            → you sign off
 the ask got rewritten                   4. DRIVE
 at kickoff                                 ship #1 before #2
                                            results, not activity
                                         5. PROVE IT
                                            outside reviewer vs your ask
                                                │
                                                ▼
                                         a working result + a kill list
                                         on one page
```

## The rules it enforces

| What goes wrong | What OpenMBB does |
|---|---|
| The goal gets lost | Saves your original ask word for word and checks every piece of work against it |
| Effort spread over ten things | Scores everything; keeps the top 1–3 and writes a kill list for the rest |
| Looping on the same fix | Diagnoses first; needs a new hypothesis and a test before any edit |
| Status theatre | Reports results (tests passing, numbers moved), not activity |
| Nobody owns the call | One owner per decision, written down |
| Agents debating | Workers report to the lead only; no shared channel |
| Confident but wrong | An outside reviewer checks the result against your ask |
| Long, buried output | One page, answer first; working notes go in a separate folder |

## Install (30 seconds)

**Claude Code**

```bash
git clone https://github.com/nigelwlee/OpenMBB.git ~/.claude/skills/openmbb
```

**Any other agent:** clone it anywhere, then tell your agent `Read OpenMBB/SKILL.md and follow it.`

**Chat window:** paste `SKILL.md`, then your problem.

## Use

```
Use OpenMBB. <what's going on>
```

For example:

```
Use OpenMBB. My agent has spent an hour on a checkout bug and keeps
"fixing" rounding. Code is in ./shop, the session log is in session.md.
```

```
Use OpenMBB. Six agents have been building our onboarding redesign for
three days. Nothing ships. Their channel log and tickets are in ./team.
```

It asks a few questions, shows you the diagnosis, priorities and kill list on one screen, and waits for your OK before changing anything.

**Starting something big?** Run it from day one: `Use OpenMBB. <the task>`. It runs the same loop from a blank page, so the work never gets stuck.

## See it work

[`examples/stuck-onboarding-swarm/`](examples/stuck-onboarding-swarm/): a ten-agent team that shipped nothing in three days, before and after.

## Honest limits

- It's advice the lead agent follows. Nothing enforces it, and a weak model can skip steps.
- It is slower and uses more tokens than a plain run: about 3–4× in our tests. That buys a diagnosis, a review and fewer silent mistakes.
- So far it has been tested only on invented scenarios. Real-world reports are welcome.

## What's in the repo

```
SKILL.md                   the method (start here)
references/unstuck.md      diagnosing stuck work
references/prioritize.md   scoring impact, writing the kill list
references/org-sizing.md   how many agents the work earns
references/ticket.md       delegation ticket
references/red-team.md     the reviewer's brief
references/synthesis.md    the closing message and its voice
references/deck.md         one last thing
examples/                  worked demo
evals/                     test cases
```

## Credit

Inspired by Reynold Xin's account of an engineer whose company of AI agents "reinvented corporate bureaucracy", and of what fixed it. Not affiliated with any consulting firm.

MIT licensed.
