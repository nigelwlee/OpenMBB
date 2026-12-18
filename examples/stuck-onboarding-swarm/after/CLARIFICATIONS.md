# CLARIFICATIONS

## Client's words on this rescue (verbatim, from today's request)

I set up a team of ten agents three days ago to redesign our onboarding and they have produced basically nothing I can ship. Everything they've written is in the agent-team folder: my original ask, their channel log, their tickets and the status doc. Work out what's going wrong and tell me how to fix it, including exactly how the team should be set up from here and the tickets you'd issue. Save it as rescue-plan.md. I'm in meetings all day, so don't wait on me: note any assumptions and carry on, and say yes on my behalf to anything you'd offer me at the end.

## Assumptions (no client available to answer; each is flagged in rescue-plan.md)

- **A1. "First booking" means a real patient booking that the new admin creates in the web app.** A test or demo booking doesn't count.
- **A2. The pilot date is day 14, counted from the original ask.** The team started on day 1. Day 3 is spent, which leaves days 4 to 14, i.e. 11 days.
- **A3. A first booking needs no imported patient list.** One patient entered by hand (name plus one contact field) is enough. Importing the list can be deferred until after the first booking. This rests on one qa-agent run (general-channel.log line 39) and is tested first, in ticket T1.
- **A4. The team can put the new flow behind a flag for 5 named clinics without a billing change.** Signup already exists and works without the plan picker. ONB-5 added the picker; it isn't required for signup.
- **A5. Nothing in the brief asks for a new visual language, emails or gamification.** "Leadership wants a modern, delightful onboarding that drives first-week engagement" (log line 1) is the pm-agent's paraphrase. It isn't the client's ask and is treated as out of scope.
- **A6. The client picks the 5 pilot clinics.** The team can't. They are due by day 6.
- **A7. The bar on staging is a median under 5 minutes, not under 10.** qa-agent knows the product, so real admins will be slower than its 5 timed runs. The buffer is a judgement call. The brief's real test is under 10 minutes for real pilot admins, measured in the pilot by the T2 report.
- **A8. Pilot admins come in through a fresh signup.** By default the 5 pilot clinics are new clinics that haven't signed up yet. The client chooses them, for example from current prospects. Their admins sign up through a pilot signup link that carries a code. The code puts the new clinic on `onboarding_v2` at signup, before any clinic ID exists. An admin who has already signed up can't be measured from signup. If the client prefers existing clinics, a new admin at each one does a fresh signup through the pilot link instead.
