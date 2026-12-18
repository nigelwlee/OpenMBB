# OpenMBB

A management consultant for your AI agents.

OpenMBB is one markdown skill that turns any capable agent into an engagement lead: it takes a big, messy task or decision, structures it, staffs a team of agents sized to the problem, drives them to one answer, has that answer attacked by an independent reviewer, and hands you something you can act on.

No code and no dependencies. It works in any tool that can read a markdown file.

## Why

Teams of agents fail the way companies do:

1. They talk more than they work.
2. Nobody knows who owns a decision.
3. The original ask degrades as it passes down the hierarchy.

OpenMBB is the set of countermeasures:

| Failure | Countermeasure |
|---|---|
| Talking instead of working | Tree-only communication: workers report to their lead, never to each other |
| No decision owner | One named owner per decision, kept in a decisions log |
| The ask degrades | Your brief is copied **verbatim** into every ticket, all the way down |
| Confident but wrong answers | An independent red-team that sees only your brief and the draft |
| Unfocused work | An issue tree and a starting hypothesis, signed off by you before work starts |
| Long, unfocused output | A house style: answer first, data-backed, about one page, working papers kept separate |
| Too many agents | The org is sized to the problem; small tasks get no team at all |

## How an engagement runs

1. **Intake**: saves your brief word for word, asks up to five questions.
2. **Structure**: issue tree, starting hypothesis, proposed team. Waits for your sign-off.
3. **Staff and delegate**: one ticket per branch.
4. **Drive**: checks returning work against your brief, records decisions.
5. **Synthesize**: one answer, not a stack of reports.
6. **Red-team**: independent review before you see it.
7. **Deliver**: answer first, then evidence, risks, next steps.
8. **One last thing**: you'll see.

## Install

**Claude Code**

```bash
git clone <this-repo-url> ~/.claude/skills/openmbb
```

Then ask for it by name ("use OpenMBB to...") or just give Claude a big enough problem.

**Any other agent** (Codex, Cursor, Gemini CLI, a chat window)

Clone the repo anywhere, then tell your agent:

```
Read SKILL.md in the OpenMBB folder and follow it for this task: <your task>
```

In a chat window with no file access, paste the contents of `SKILL.md` followed by your task. Without subagents, OpenMBB runs the same method as a single agent.

## Use

```
Use OpenMBB. We have 14 months of runway and three product lines. Should we
cut one, and if so which?
```

```
Use OpenMBB to migrate this monolith's billing module into its own service.
```

```
Use OpenMBB. My team of agents has been working on the onboarding redesign
for two days and has nothing to show for it. Fix it.
```

## What's in the repo

```
SKILL.md                 the method (start here)
references/ticket.md     delegation ticket template
references/org-sizing.md how many agents a task earns
references/red-team.md   the reviewer's brief
references/rescue.md     fixing an agent team that is already stuck
references/deck.md       the last thing
evals/                   test cases
```

## Credit

Inspired by Reynold Xin's account of an engineer whose company of AI agents "reinvented corporate bureaucracy", and of what fixed it. OpenMBB is not affiliated with any consulting firm.

## License

MIT
