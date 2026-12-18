# Ticket T1: Shortest path from signup to first booking (owner: swe-agent-1)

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
What is the shortest path in the web app from a completed signup to a confirmed first patient booking? Build that path behind the `onboarding_v2` flag so a new admin finishes it in under 10 minutes without help.

## Why it matters
This is priority 1. One measured run of today's flow (qa-agent, general-channel.log line 39) took 11 screens and 25 minutes, 2.5x the target. It also forced a patient-list import before any booking could be made. Hypothesis: the forced import is the main cost. It may also explain part of the 40% who never book, but that hasn't been tested. Test this before you build. If the timing points somewhere else, the evidence wins.

## Deliverable
1. **By end of day 4: the screen map, reported to the lead.**
   - Make a fresh signup on staging and time every one of the 11 screens.
   - For each screen, mark it "required for a first booking" or "can move after the first booking", with a reason.
   - Include a one-line verdict on the hypothesis.
   - The lead confirms or changes D6 on day 5. Don't start building until then.
2. **By end of day 9: the flow merged behind `onboarding_v2`.**
   - Signup goes straight to "book your first patient".
   - Deferred setup (patient-list import and anything else the map marks deferrable) appears after the first booking as a short "next steps" list. This replaces the old checklist idea (ONB-3).
   - Every remaining screen says, in plain on-screen text, what to do next. Use the existing design system and components; no new visual language.
   - The flag is set at signup. A signup arriving through the pilot signup link (with its pilot code) is put on `onboarding_v2`. Every other signup gets the current flow (A8).
3. **A one-page note to the lead:** what changed, the files touched, and your own timed run.

## Done means
- Your own run passes: a fresh staging signup through the pilot link reaches a confirmed booking in under 10 minutes using only on-screen text.
- A signup without the pilot code gets the current flow, unchanged, and its existing tests pass.
- `git diff --stat <base> HEAD -- billing/ <pricing paths>` returns nothing. The base commit and paths are in decisions log D4.
- No mobile code changed.
- Existing test suite passes. New tests cover these three cases:
  - booking with a quick-added patient
  - signup with the pilot code vs without it
  - deferred import still reachable after the first booking

## You own
- Screen order, copy, which screens move after the first booking (within D6 as confirmed by the lead), and implementation details.

## You do not own
- **Event names and the flag name.** They are fixed by the lead in D7: `onboarding_signup_completed`, `onboarding_first_booking_created`, flag `onboarding_v2`. Event code is owned by data-agent (T2); don't touch it. If your flow bypasses the existing signup-completed or booking-created points, tell the lead.
- **The patient record.** Use the existing create-patient endpoint with name plus phone or email. If it can't accept that, stop and tell the lead. Don't change the schema yourself.
- **Anything in billing, pricing, plans, email or mobile.**
- **Pilot clinic selection.** That belongs to the client.

## Report to
The lead, and only the lead. There is no shared channel. If you need something from another worker, ask the lead.

Return: (1) the answer in one or two sentences, (2) the evidence with file paths and timings, (3) your confidence and what would change it, (4) anything that contradicts the hypothesis or affects T2/T3, (5) the decisions you made, each with a reason.
