# Rescue mode

You have been called into a team of agents that is already running and not delivering. Diagnose before you change anything; the fix depends on which failure you find.

## 1. Recover the brief

Find the original request in the requester's own words. If it only exists as paraphrases in tickets and docs, ask the requester to restate it. Save it verbatim as `THE BRIEF`. Often this step alone exposes the problem: the team's current goal and the brief no longer match.

## 2. Diagnose

Look at what the agents have actually produced: messages, tickets, docs, commits.

| Symptom | What to look for | Failure |
|---|---|---|
| Lots of activity, little output | Ratio of discussion to finished work; shared channels where many agents weigh in; agents waiting on consensus | Talking instead of working |
| Decisions made twice, reversed, or never made | Open questions with no named owner; two agents deciding the same thing differently | Nobody owns the decision |
| Finished work that misses the point | Compare each ticket's wording with `THE BRIEF`; note where the meaning shifted and at which layer | The ask degraded on the way down |
| Workers blocked on each other | Dependencies between workers that aren't written down as contracts | Branches that overlap |

Write the diagnosis in a few lines, with one concrete example for each failure you found. Show it to the requester.

## 3. Restructure

Then run the normal engagement from step 2 (Structure), keeping whatever finished work survives a check against `THE BRIEF`:

- Close shared debate channels. Communication goes up and down the tree only.
- Give every open decision one owner and settle the ones that are yours now.
- Redraw the branches so they don't overlap, and reissue tickets with `THE BRIEF` pasted in verbatim.
- Cut agents that have no branch to own.

Get the requester's sign-off on the new plan before restarting work, as in a normal engagement.

## 4. Report

The deliverable follows the normal structure and length: the diagnosis in a few sentences, then what the requester does first, then the evidence for each failure, then the new setup. Put the reissued tickets in their own file so the plan stays short enough to act on.
