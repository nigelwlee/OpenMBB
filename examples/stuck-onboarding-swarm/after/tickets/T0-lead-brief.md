# Brief T0: Lead for the onboarding rescue (a fresh agent; replaces pm-agent)

## THE BRIEF (client's words, verbatim; do not reinterpret)
New clinic admins take way too long to get going. Median time from signup to their first real patient booking is 3.5 days and about 40% never make a booking at all. I want a new admin to be able to get from signup to their first booking in under 10 minutes, on their own, without talking to support. Redesign the onboarding to do that. Web app only for now. Don't touch billing or pricing pages, legal is mid-review on those. I'd like something we can put in front of 5 pilot clinics in two weeks.

## CLARIFICATIONS (verbatim)
### Client's words on this rescue (verbatim, from today's request)

I set up a team of ten agents three days ago to redesign our onboarding and they have produced basically nothing I can ship. Everything they've written is in the agent-team folder: my original ask, their channel log, their tickets and the status doc. Work out what's going wrong and tell me how to fix it, including exactly how the team should be set up from here and the tickets you'd issue. Save it as rescue-plan.md. I'm in meetings all day, so don't wait on me: note any assumptions and carry on, and say yes on my behalf to anything you'd offer me at the end.

### Assumptions (no client available to answer; each is flagged in rescue-plan.md)

- **A1. "First booking" means a real patient booking that the new admin creates in the web app.** A test or demo booking doesn't count.
- **A2. The pilot date is day 14, counted from the original ask.** The team started on day 1. Day 3 is spent, which leaves days 4 to 14, i.e. 11 days.
- **A3. A first booking needs no imported patient list.** One patient entered by hand (name plus one contact field) is enough. Importing the list can be deferred until after the first booking. This rests on one qa-agent run (general-channel.log line 39) and is tested first, in ticket T1.
- **A4. The team can put the new flow behind a flag for 5 named clinics without a billing change.** Signup already exists and works without the plan picker. ONB-5 added the picker; it isn't required for signup.
- **A5. Nothing in the brief asks for a new visual language, emails or gamification.** "Leadership wants a modern, delightful onboarding that drives first-week engagement" (log line 1) is the pm-agent's paraphrase. It isn't the client's ask and is treated as out of scope.
- **A6. The client picks the 5 pilot clinics.** The team can't. They are due by day 6.
- **A7. The bar on staging is a median under 5 minutes, not under 10.** qa-agent knows the product, so real admins will be slower than its 5 timed runs. The buffer is a judgement call. The brief's real test is under 10 minutes for real pilot admins, measured in the pilot by the T2 report.
- **A8. Pilot admins come in through a fresh signup.** By default the 5 pilot clinics are new clinics that haven't signed up yet. The client chooses them, for example from current prospects. Their admins sign up through a pilot signup link that carries a code. The code puts the new clinic on `onboarding_v2` at signup, before any clinic ID exists. An admin who has already signed up can't be measured from signup. If the client prefers existing clinics, a new admin at each one does a fresh signup through the pilot link instead.

## Your question
By day 14, can 5 new pilot clinics sign up on `onboarding_v2` with a measured staging median under 5 minutes from signup to first booking? Can the client watch the real number daily?

## Inputs
- rescue-plan.md
- engagement/decisions-log.md
- engagement/impact-scoring.md
- tickets T1 to T3 and RT

Do not read the old #general channel. Do not take on any of its threads.

## Day 4 actions
1. **Stop all 10 old sessions.** Close #general to all agents.
2. **Close the ONB-5 PR unmerged.** Record `<base>` (the main commit from before day 1) and the pricing page paths in D4. Then confirm `git diff --stat <base> main -- billing/ <pricing paths>` is empty. If it isn't, old-team work has landed: revert it before anything else.
3. **Start fresh sessions of swe-agent-1, data-agent and qa-agent.** Give each its ticket file as the whole prompt. Give them no access to any shared channel. Their only output route is a report to you.
4. **Cancel the vision workshop and the working group.**

## You own
- Every decision in the decisions log marked "Lead".
- Any new decision that doesn't change the client's brief. Each gets one line: decision, owner, reason.
- **D6 on day 5.** Confirm or change the import deferral from T1's screen map.
- **Kill or rescope work when evidence makes it pointless.** Add it to the kill list.
- **Bringing swe-agent-3 back from reserve, with a ticket,** if T1 reports that the patient endpoint needs backend work.

## You do not own (escalate to the client in one message, with the options and your recommendation)
- Anything that changes the brief: the 10-minute target, web-only, the billing/pricing ban, the 5 clinics, the 2-week date.
- Choosing the pilot clinics (due from the client on day 6).
- Moving the staging bar (D9).

## Rules
- **Check every worker report against THE BRIEF above,** not against your memory of it. Send back anything that drifted.
- **Ship T1 end to end before adding scope.** If the day-9 merge is at risk, cut to the import deferral alone.
- **Status reports carry numbers only,** in the form "T1 screen map: import screen <n> of 25 min; T2 baseline median <n> days, <n>% no booking". Never colours, message counts or "alignment".
- **On day 10, give the red-team only RT-red-team-brief.md and the build.** Fix the must-fixes that hold up. Log rejections with a reason.

## Deliverable to the client
- **Day 13:** a go/no-go in five lines.
  - The 5 run times and their median.
  - The T2 baseline.
  - Rollback tested yes/no.
  - Billing diff empty yes/no.
  - Your call.
- **From day 14:** the T2 numbers, one line daily.

## Report to
The client only.
