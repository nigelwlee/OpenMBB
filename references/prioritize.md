# Finding the impact

Most stuck or sprawling work has one or two things that matter and a long tail that doesn't. Your job is to find the one or two, say no to the tail out loud, and put everything behind what's left.

## 1. List everything in play

Write one line per item. Be exhaustive; a hidden item can't be killed.

- **Unstuck:** open tickets, half-built features, branches, failing tests, open threads and debates, attempted fixes, side quests the agents started on their own.
- **Fresh start:** the branches of the issue tree, plus every idea or request already on the table.

## 2. Score each item

Score impact and effort from 1 to 3. Impact is always measured **against `THE BRIEF`**, not against what seems generally good.

| Score | Impact (against the brief) | Effort |
|---|---|---|
| 3 | The brief can't be met without it | Days, or several agents |
| 2 | Moves the brief's goal measurably | Hours |
| 1 | Nice to have, or serves a different goal | Minutes |

Give each score a one-line reason tied to evidence: "Import step takes 20 of the 25 minutes (qa timing)", not "seems important".

## 3. Pick and kill

- **The 80/20 test:** if only one thing ships, which one gets the client closest to `THE BRIEF`? That is priority #1.
- Take at most three priorities. Prefer impact 3; break ties on lower effort.
- **Impact 1 goes on the kill list**, whatever its effort. Cheap work on the wrong thing is still the wrong thing.
- **Anything that contradicts a constraint in the brief is killed immediately**, and if it is in progress, reverted.
- Impact-2 items that don't make the top three go under "Later", not on the kill list.

## 4. Write it down

```markdown
## Priorities
1. <item>: <why it matters, with evidence> | owner | done when <check>
2. ...

## Kill list (stopped for good)
- <item>: <one-line reason>

## Later (postponed, not dropped)
- <item>: <what has to be true first>
```

Show both to the client. The kill list matters as much as the priorities: it is what frees the effort, and the client has to be able to see it in order to veto it.

## When to rescore

Rescore when a priority ships, when evidence contradicts a score, or when the client changes the brief. Don't rescore because someone argues for their item; ask for evidence instead.
