# Sizing the org

Every agent costs tokens, time and a hand-off, and every hand-off loses some detail. Add an agent only when it buys more than it costs.

## How many workers

Count the branches of the issue tree that can be worked on independently. That is your number of workers.

| The task | The org |
|---|---|
| You can do it well in one pass | Just you. No tickets, no workers. |
| 2–6 independent branches | You as lead, one worker per branch, one red-team reviewer. |
| More than about 6 branches | Group branches into workstreams. One sub-lead per workstream, each with its own workers. One red-team reviewer for the whole. |
| A branch is itself large | Its worker becomes a sub-lead and splits it further, using the same rules. |

Signs you have too many agents: two workers need each other's output to start; a worker's ticket takes longer to write than the work would take to do; workers return overlapping findings.

Signs you have too few: one worker's ticket holds several unrelated questions; a branch comes back shallow because the worker ran out of room.

## Layers

Keep the tree as flat as it can be. A lead can hold about six reports' work in mind and still check each one against the brief. Add a layer only past that point. Each layer is another place the work can drift, which is why the brief travels verbatim.

## Roles

Don't create roles by title. A "PM agent" or "strategy agent" with no specific question to answer will produce commentary. Each worker exists because one branch of the tree needs an owner.

The roles that always exist on any engagement larger than solo:

- **Lead (you).** Owns the answer, the plan, the decisions log and the client relationship.
- **Workers.** Each owns one branch.
- **Red-team reviewer.** Owns nothing in the work, and for that reason can attack it.

## For build tasks

Split along seams where the pieces meet through a contract you can write down in the ticket: an interface, a file format, a schema. Decide those contracts yourself before delegating, and record them in the decisions log. Workers who have to negotiate an interface with each other will recreate the debate channel.

## Tell the client

In the engagement plan, state the org in one or two lines: how many workers, on which branches, and why not fewer. The client is paying for it.
