# Rescue plan: aim the team at one number, minutes from signup to first booking, and the day-14 pilot is still reachable

## The result

- **What's wrong:** the team is building a different product from the one you asked for. Nobody owns a decision. Status reports count activity, not results.
- **The fix:**
  - Replace the 10-agent free-for-all with a lead, 3 workers and 1 reviewer.
  - Kill 5 of the 8 tickets, defer 1 and fold 2 into new tickets.
  - Point all the work at one number, minutes from signup to first booking.
- **Where to start:** with the only real finding from three days. qa-agent timed today's flow: 11 screens, a forced patient-list import, 25 minutes.

*Status: self-approved on your behalf, as you asked. You can veto any line.*

## Why it's stuck (three failures, one piece of evidence each)

- **The ask drifted:** the kickoff said "modern, delightful onboarding that drives first-week engagement" (general-channel.log l.1). None of the 8 tickets mentions first booking or 10 minutes.
- **Talk, no owner:** 214 messages and 0 tickets closed (status.md). "In-app primary" (l.6) was reversed to "email primary" (l.20), and pm-agent's answer was a working group (l.23).
- **Constraints broken under a green status:** there is a 600-line PR on billing/plan_select.tsx (tickets.md, ONB-5), yet status reads GREEN, "Risks: none identified".

## What to do next

| When | Who | Action | Done when |
|---|---|---|---|
| Day 4 | You | Start a fresh lead agent with tickets/T0-lead-brief.md as its prompt. | Lead running |
| Day 4 | Lead | Stop all 10 old sessions and close #general. Close the ONB-5 PR unmerged. Cancel the workshop. Start fresh sessions of swe-agent-1, data-agent and qa-agent with T1-T3. | PR closed, billing/pricing diff against the pre-day-1 base empty (D4), 3 tickets out |
| Day 4 | swe-agent-1 | Time each of the 11 screens and mark which are needed for a first booking (T1 step 1). | Screen map with timings to the lead |
| Day 5 | Lead | Confirm or change "import moves after first booking" based on the screen map. | D6 settled in the decisions log |
| Day 5 | data-agent | Instrument the current flow. Reproduce your 3.5-day median and 40% no-booking from production data. | Baseline matches, or the gap is explained |
| **Day 6** | **You** | **Name 5 pilot clinics.** Each admin signs up fresh through a pilot link. By default these are new clinics; existing clinics work if a new admin signs up through the link. | 5 names to the lead |
| Day 9 | swe-agent-1 | New flow merged behind `onboarding_v2`. Only pilot-link signups get it. | Own run under 10 min; non-pilot flow unchanged; tests pass |
| Day 10 | qa-agent, then red-team | 5 timed runs from fresh accounts. A fresh reviewer then checks the build against your brief. | Median under 5 min, every run under 10, 5/5 booked |
| Day 13 | Lead, to you | Go/no-go with run times, baseline, rollback tested, billing diff empty. | Five-line go/no-go |
| Day 14 | Lead | Pilot links go to the 5 clinics. The T2 report reruns daily. | Pilot live, minutes-to-first-booking visible |

## How the team is set up from here: 3 agents kept, 2 fresh, 1 on reserve, 6 stood down

```
Lead (fresh agent, brief T0): owns the decisions log; the only route to you
├── T1  swe-agent-1  (fresh session)  build the shortest path to first booking
├── T2  data-agent   (fresh session)  measure signup-to-first-booking
└── T3  qa-agent     (fresh session)  prove it on staging, ready the pilot, call go/no-go
Red-team (fresh agent, brief RT): no part in the work; sees only your brief and the build (day 10)
Reserve: swe-agent-3, called in by the lead only if T1 needs backend work
```

- **Why three workers:** there are three independent branches: build, measure, verify. Each has its own pass/fail check, and the builder doesn't grade its own work.
- **How "no shared channel" is enforced:**
  - Each worker session starts with only its ticket file and no channel access.
  - Its only output is a report to the lead.
  - The lead fixes the event names, the flag and the patient endpoint before the tickets go out (decisions log D7). Event code belongs to data-agent alone, so no two workers edit the same code or negotiate with each other.
- **Status is numbers only,** for example "median 4 min, 5/5 booked". No colours, no message counts.
- **Standing down:**
  - pm-agent: replaced by the lead.
  - design-agent-1 and design-agent-2: no visual-language work.
  - growth-agent: email is out of the first-booking path.
  - swe-agent-2: badges are killed.
  - research-agent: the survey is done.

## Tickets to issue (full text in tickets/, each carrying your brief verbatim)

| Ticket | Owner | Question it answers | Pass/fail check |
|---|---|---|---|
| T0 Lead brief | Fresh lead agent | Can 5 new pilot clinics sign up on the new flow by day 14, with a staging median under 5 min, and can you watch the real number daily? | Day-13 go/no-go with numbers. Every decision logged with one owner. |
| T1 First-booking path | swe-agent-1 | What is the shortest web path from signup to a confirmed first booking? Build it for pilot-link signups. Step 1: per-screen timing tests the import hypothesis before any code. | Fresh signup reaches a booking in under 10 min on on-screen text alone. Non-pilot flow unchanged. Zero billing/pricing diffs. No mobile changes. Tests pass. |
| T2 Measure it | data-agent | Median minutes to first booking, and % booked within 10 min / 24 h / 7 days, by flow. | Baseline reproduces 3.5 days and about 40%, or explains the gap. A staging booking matches the stopwatch within 1 min. |
| T3 Prove it and ready the pilot | qa-agent | Does a new admin finish in under 10 min unaided? Is the pilot ready? | 5 fresh runs: median under 5 min, all under 10, 5/5 booked. Rollback tested. Pilot link checked. Run-book written. |
| RT Red-team | Fresh reviewer | Does the build meet your brief, judged from the brief alone? | Own timed run plus a must-fix list to the lead. |

## Why this will work

- **The only measurement points at a fix.** 25 minutes is 2.5x your target, and the flow forces a patient-list import before any booking (l.39). Taking a gate out of the path should be smaller than a redesign. That is an assumption until the day-4 timing confirms where the minutes go.
- **Most of the current work can't move your number.** 7 of the 8 tickets score impact 1 against your brief, or break one of its constraints (ONB-5 billing, ONB-7 mobile). Only the checklist (ONB-3) scores 2 (impact-scoring.md).
- **The plan has slack.** 11 days remain (days 4-14). The build is due on day 9, which leaves 4 days for checks, fixes and readiness.

## Killed, and why

| Item | Reason | When |
|---|---|---|
| ONB-5 plan picker, 600-line billing PR | Breaks "Don't touch billing or pricing pages". Close it unmerged. | Now |
| ONB-7 mobile parity | Breaks "Web app only for now". | Now |
| ONB-1 palette, illustration, tone | No link to the 25 minutes. The palette is at v4 with no agreement (l.34-35). | Now |
| ONB-4 badges and streaks (12-badge prototype) | Serves "first-week engagement", not first booking, and adds screens. | Now |
| ONB-8 41-page survey | No reader (l.27), and doesn't answer what takes 25 minutes in your flow. | Now |
| #general, working group, vision workshop | More alignment with nothing shipped. | Now |
| ONB-3 standalone checklist | Folded into T1 as a short "next steps" list after the first booking. | Folded |
| ONB-6 engagement dashboard | Wrong metrics. Replaced by T2. | Folded |
| ONB-2 7-email drip | Can't change a 10-minute, single-sitting number. Revisit for pilot admins who don't book. | Later |

Doing nothing isn't an option. The current plan's next step is a day-4 vision workshop (status.md), and no ticket would produce a timed first booking by day 14.

## Risks and assumptions (decisions taken on your behalf are marked)

- **A fast flow may not fix the 3.5 days or the 40%.** The delay may be waiting time, for example until a real patient calls, not time spent in the flow. T2 shows this if pilot admins finish setup quickly but their first real booking still comes days later. If so, the lead brings you that number in week 1 of the pilot, with options. The email drip (deferred) is one candidate.
- **The import hypothesis rests on one run.** The day-4 timing tests it. If something else dominates, T1 targets that instead.
- **The patient record may not support quick-add.** If the existing create-patient endpoint won't accept a name plus one contact field, swe-agent-3 comes off reserve.
- **The schedule is tight.** If the day-9 merge slips, ship the minimum: the import deferral alone.
- **Assumptions to veto** (all 8 are in CLARIFICATIONS.md):
  - Pilot admins sign up fresh through a pilot link, because the metric starts at signup (A8). If prospects can't be found in time, use a new admin at an existing clinic.
  - The staging bar is a median under 5 minutes, because qa-agent knows the product (A7).
- **Decisions taken on your behalf** (decisions-log.md):
  - Success means minutes to first booking, not engagement.
  - In-app, not email.
  - No new visual language.
  - Close the billing PR unmerged.
  - Web only.
  - The team is restructured as above.
  - Pilot admins come in through a fresh signup.
  - Sign-off is self-approved.
  - Yes to the deck: openmbb-deck.html.

Working papers (impact scoring, decisions log, assumptions, ticket briefs) are in this folder; the red-team findings are not included in the demo.
