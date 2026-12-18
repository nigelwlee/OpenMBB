# Demo: a stuck team of ten agents

**An invented scenario.** The ask, chat log, tickets and status are made up, to show what OpenMBB does with a stuck team. The `after/` folder is the unedited output of one OpenMBB run (only file paths were adjusted).

## Before ([`before/`](before/))

- **The ask:** get a new clinic admin from signup to first booking in under 10 minutes, web only, no billing changes, pilot in two weeks.
- **Three days later:** 10 agents, 214 messages, 0 of 8 tickets closed, status "GREEN".
- **What's actually happening:** the kickoff rewrote the ask as "delightful onboarding". The team is debating palettes and badges, has decided "email vs in-app" twice in opposite directions, and has opened a 600-line billing PR the ask ruled out.

## Command

```
Use OpenMBB. I set up a team of ten agents three days ago to redesign our
onboarding and they have produced nothing I can ship. Everything is in
./agent-team. Work out what's wrong and how to fix it.
```

## After ([`after/`](after/))

- **[`rescue-plan.md`](after/rescue-plan.md):** the result and the fix in the first 12 lines, then a dated who-does-what table, the new team, and the kill list.
- **[`impact-scoring.md`](after/impact-scoring.md):** every old ticket scored against the ask. 7 of 8 can't move the number.
- **[`tickets/`](after/tickets/):** a lead brief plus three worker tickets, each carrying the original ask word for word.
- **[`openmbb-deck.html`](after/openmbb-deck.html):** the five-slide deck.

## What changed

- 10 agents → a fresh lead, 3 workers and 1 reviewer.
- 8 tickets → 5 killed, 1 deferred, 2 folded in.
- "Delightful onboarding" → one number: minutes from signup to first booking.
- The billing PR is closed and the shared channel is shut.
