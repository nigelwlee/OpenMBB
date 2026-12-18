# Ticket T3: Prove it on staging, then make the pilot ready (owner: qa-agent)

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
Does a new admin on `onboarding_v2` get from signup to a first booking in under 10 minutes, unaided? Is everything in place for 5 pilot clinics to sign up on it through the pilot link from day 14?

## Why it matters
This is priority 3, and it's the go/no-go for the pilot. You made the only real measurement in the first three days (25 minutes, 11 screens: general-channel.log line 39). Repeat that measurement on the new flow, under the same conditions.

## Deliverable
1. **Day 4, written by end of day:**
   - The timed-run protocol: a fresh account through the pilot link, only on-screen text, no prior knowledge used, stopwatch from signup submitted to booking confirmed.
   - Your test cases for T1's flow.
   Send both to the lead.
2. **Day 10, once T1 is merged:** 5 timed runs, each from a fresh account. Report each run's minutes, the median, and every point where you hesitated or needed knowledge the screen didn't give.
3. **Day 12: a one-page pilot run-book:**
   - how each of the 5 clinics the client names receives its pilot signup link, and a check that a signup through that link lands on `onboarding_v2` (A8)
   - how to stop the pilot link and route new signups back to the current flow (rollback)
   - what an admin who gets stuck sees, and who answers
   - where the T2 report is
   - a check that billing and pricing are untouched in the release
4. **Day 13:** a go/no-go line to the lead, with the numbers.

## Done means
- **Go requires all of these:**
  - The median of 5 runs is under 5 minutes, and every run is under 10 (D9).
  - All 5 reach a confirmed booking without support.
  - A signup without the pilot link gets the current flow, unchanged.
  - `git diff --stat <base> main -- billing/ <pricing paths>` shows no changes in the release. The base commit and paths are in decisions log D4.
  - Rollback is tested once on staging.
- **Otherwise it's a no-go.** List the screens that cost the time and send them back to T1 through the lead.

## You own
- The test protocol, the test cases, the run-book content and the go/no-go call on the evidence.

## You do not own
- **Fixing the flow.** That's T1. Send findings to the lead, not to swe-agent-1.
- **Metric definitions.** That's T2.
- **Which clinics are in the pilot.** That's the client.
- **Changing the bar.** The client sets it, through the lead.

## Report to
The lead, and only the lead. No shared channel.

Return: (1) the answer in one or two sentences, (2) the evidence (run times, screens), (3) your confidence and what would change it, (4) anything that affects T1/T2, (5) the decisions you made, each with a reason.
