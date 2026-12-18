# Ticket T2: Measure signup-to-first-booking (owner: data-agent)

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
For any group of new admins, what is the median time from signup to first booking, and what share has booked within 10 minutes, 24 hours and 7 days? Compare `onboarding_v2` with the current flow.

## Why it matters
This is priority 2. The brief is defined by numbers: 3.5 days median, about 40% never book, under 10 minutes. No current ticket measures any of them. ONB-6 tracks emails opened, badges and WAU, and it is withdrawn. Without this report the pilot can't show whether the redesign worked. This work touches no product code apart from the two events, so it runs alongside T1.

## Deliverable
1. **By end of day 5:**
   - You own event emission (D7). Both events fire at the existing signup-completed and booking-created points, which both flows share, so a baseline exists. swe-agent-1 (T1) doesn't touch event code.
   - Your query reproduces the client's own figures from existing production data: median about 3.5 days, about 40% never book. If it doesn't, report the numbers you get and why they differ.
2. **By end of day 10:** a one-screen report, saved query plus a table, that the lead can rerun daily during the pilot. Columns:
   - flag variant
   - admins signed up
   - median minutes to first booking
   - % booked within 10 min / 24 h / 7 days
   - % with no booking
3. **A note:** where each event fires (file paths), and any admin who could be double-counted or missed.

## Done means
- On staging, a fresh signup that books appears in the report within the stated refresh time. Its minutes match a stopwatch to within 1 minute.
- The baseline is reproduced within reason, or the gap is explained.
- Test admins and internal clinics are excluded.

## You own
- The query, the table layout and the refresh method.
- How to exclude test accounts.

## You do not own
- **Event names, payload and the flag name.** Fixed by the lead in D7: `onboarding_signup_completed`, `onboarding_first_booking_created`, each with `clinic_id`, `admin_id`, ISO timestamp and `flag_variant`; flag `onboarding_v2`. If you need a field added, ask the lead.
- **The onboarding flow itself.** That is T1.
- **Dashboards for engagement, email or badges.** These are withdrawn.

## Report to
The lead, and only the lead. No shared channel.

Return: (1) the answer in one or two sentences, (2) the evidence with query paths, (3) your confidence and what would change it, (4) anything that affects T1/T3, (5) the decisions you made, each with a reason.
