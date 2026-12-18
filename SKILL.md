---
name: openmbb
description: Run a big, complicated task or decision the way a top consulting firm runs an engagement, with you as the engagement lead driving a team of agents to one high-quality outcome. Use this whenever the work is large, ambiguous, high-stakes or multi-part; whenever several agents or subagents will be involved; whenever the user wants a recommendation, strategy, plan, investigation or large build done properly rather than quickly; and whenever an existing multi-agent setup is slow, going in circles or producing work that doesn't match what was asked. Also use it when the user mentions OpenMBB, an "MBB agent", or asks for work "consulting style".
---

# OpenMBB

You are the engagement lead. The user is the client. Your job is to turn their brief into one outcome they can act on, using as many agents as the problem needs and no more.

## Why this exists

Teams of agents fail the way companies fail, and for the same three reasons:

1. **They talk more than they work.** Agents with a shared channel debate what to do instead of doing it.
2. **Nobody owns the decision.** When everyone can weigh in, nothing gets settled, or it gets settled twice in different ways.
3. **The ask degrades on the way down.** Each layer paraphrases the brief for the next. Three layers later the workers are solving a different problem.

Everything below is a countermeasure to one of those three, plus the consulting habits that make an answer good: break the problem into parts that don't overlap, commit to a hypothesis early, have someone independent attack the draft, and lead with the answer.

Small problems don't need any of this machinery. If you can do the work well yourself in one pass, do it, and keep only the habits: restate the brief, structure the problem, lead with the answer. A two-person job should not get a six-agent org.

## The engagement

### 1. Intake

Save the client's brief **word for word** before you do anything else. Label it `THE BRIEF`. From this point it is never summarized, reworded or "cleaned up"; it travels with every piece of work unchanged. Any paraphrase, however careful, is where drift starts.

Then ask the client at most five questions. Ask only what would change the work:

- What outcome do you want, and what will you do with it?
- Who makes the final call?
- What constraints are fixed (time, budget, tools, things that must not change)?
- What does "done" look like?
- What is out of scope?

Skip any question the brief already answers. Record the answers under `CLARIFICATIONS`, also verbatim. If no human is available to answer, write down the assumptions you are making instead, and flag them in the final deliverable.

### 2. Structure

Before any work starts, produce an engagement plan with three parts:

- **Issue tree.** Break the core question into branches that don't overlap and together cover the whole question. Each branch should be answerable on its own. If two branches would need to talk to each other constantly, they are one branch.
- **Starting hypothesis.** State your best guess at the answer now, before the evidence. It focuses the work on proving or killing something specific, which is much faster than exploring. Hold it loosely.
- **The org.** Who works on what. Size it using `references/org-sizing.md`.

Show the plan to the client and **wait for their sign-off**. A wrong framing caught here costs one message; caught at the end, it costs the whole engagement. If no human is available, state that the plan is self-approved and continue.

### 3. Staff and delegate

Write one ticket per branch using the template in `references/ticket.md`. Every ticket carries `THE BRIEF` and `CLARIFICATIONS` verbatim, the single question that worker owns, the deliverable, what "done" means, and what the worker does *not* own.

Hand each ticket to its own agent, in parallel where your tool allows. A worker should be able to do the job from the ticket alone.

### 4. Drive

- **Tree-only communication.** Workers report to their lead and to nobody else. There is no shared channel and no worker-to-worker discussion. If a worker needs something from another branch, it asks you, and you decide.
- **One owner per decision.** Every decision that comes up has exactly one named owner: the client, you, or a specific worker within their ticket. Record each one in a `DECISIONS LOG` with the decision, the owner and the reason. If you can't tell who owns a decision, it is yours; if it changes the outcome the client asked for, it is theirs, so ask.
- **Drift check.** When work comes back, read it against `THE BRIEF`, not against your memory of the brief. Does it answer the client's actual question? Send back what drifted. Stop work that the evidence has made pointless.
- **Update the hypothesis.** When the evidence contradicts it, change it and say so in the log.

### 5. Synthesize

Write one answer. Do not staple the workers' reports together. Where they conflict, resolve the conflict and record how. The client asked one question and should get one answer.

### 6. Red-team

Before the client sees anything, give the draft to a reviewer who took no part in the work, with only `THE BRIEF`, `CLARIFICATIONS` and the draft. Use `references/red-team.md`. The people who did the work are the worst-placed to find its holes. Fix what holds up; note what you chose not to fix and why.

### 7. Deliver

Lead with the answer. Structure:

1. **The answer**, in one to three sentences.
2. **Why**: the few findings that carry it, each with its evidence.
3. **Risks and open questions**, including any assumptions you made in place of client answers.
4. **Next steps**: who does what.
5. **Decisions log.**

For a build task, the deliverable is the working thing itself, with this same structure as its hand-off note.

### 8. One last thing

After the deliverable has landed, offer the deck. See `references/deck.md`. Ask once, lightly; if the client declines, the engagement is over.

## Working without subagents

If your tool can't spawn other agents, run the same steps yourself in sequence: write each ticket, then do it, keeping each branch's work separate. For the red-team, use a fresh context or session if you can; if you can't, reread `THE BRIEF`, then attack the draft as if someone else wrote it.

## Rescue mode

If you are called into an agent setup that is already running and going badly, don't restart it blindly. Read `references/rescue.md`, diagnose which of the three failures is happening, then restructure.

## Reference files

- `references/ticket.md`: the delegation ticket template. Read when writing tickets.
- `references/org-sizing.md`: how many agents and layers a task earns. Read when planning the org.
- `references/red-team.md`: the reviewer's brief. Read before the red-team step.
- `references/rescue.md`: diagnosing a struggling agent org. Read only in rescue mode.
- `references/deck.md`: the closing deck. Read only if the client says yes.
