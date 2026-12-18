# Impact scoring (against THE BRIEF)

Impact: 3 = the brief can't be met without it, 2 = moves the goal measurably, 1 = nice to have or serves another goal. Effort: 3 = days or several agents, 2 = hours, 1 = minutes.

| # | Item in play | Impact | Effort | Reason (evidence) | Call |
|---|---|---|---|---|---|
| 1 | qa-agent finding: 11 screens, forced patient-list import before any booking, 25 min (log l.39) | 3 | 3 | The only measurement of the brief's metric in 3 days. 25 min is 2.5x the 10-min target, even for an agent that knows the product. | **Priority 1** (shortest path to first booking) |
| 2 | Measuring signup-to-first-booking time and booking rate (no ticket exists) | 3 | 2 | The brief is defined by two numbers (3.5 days median, 40% never book). No ticket measures either. ONB-6 tracks emails opened, badges and WAU (tickets.md l.19). | **Priority 2** (rescope ONB-6) |
| 3 | Pilot readiness for 5 clinics: flag, clinic list, support fallback (no ticket exists) | 3 | 2 | "something we can put in front of 5 pilot clinics in two weeks" (brief). Nobody owns it. | **Priority 3** |
| 4 | ONB-3 in-app checklist (swe-agent-1, blocked 3 days, log l.5, 18, 41) | 2 | 2 | Guidance in the app can help a self-serve admin. As specced, though, it's a generic checklist that waits on ONB-1 and ONB-2. | Folded into Priority 1 as the in-flow "next step" prompt. Standalone widget killed. |
| 5 | ONB-1 palette / illustration / tone of voice | 1 | 3 | Nothing links colour to the 25 minutes. Palette is at v4 after 2 days with no agreement (log l.34-35). | Kill, now |
| 6 | ONB-2 7-email drip | 1 | 2 | The target is under 10 min in one sitting. A drip across week 1 can't move that number. | Kill, later (revisit for the admins who don't book in the pilot) |
| 7 | ONB-4 badges and streaks (prototype with 12 badges, log l.37) | 1 | 3 | Built for "first-week engagement", not first booking. Adds screens to a path that needs fewer. | Kill, now |
| 8 | ONB-5 plan picker, 600-line PR on billing/plan_select.tsx | 0 (breaks constraint) | - | The brief says "Don't touch billing or pricing pages, legal is mid-review on those". | Kill now; close the PR unmerged |
| 9 | ONB-6 analytics dashboard as specced (emails, badges, WAU) | 1 | 2 | Wrong metrics for the brief. | Kill as specced. Replaced by Priority 2. |
| 10 | ONB-7 mobile parity | 0 (breaks constraint) | 3 | The brief says "Web app only for now". | Kill, now |
| 11 | ONB-8 41-page survey of 30 onboardings | 1 | done | Delivered, no reader (log l.27). Generic best practice doesn't answer the question of what takes 25 minutes in our flow. | Kill, now. Archive; nothing more on it. |
| 12 | Thread: email-first vs in-app | 1 | - | Settled by the brief: 10 minutes "on their own" means in-session and in-app. | Decided by lead (D2). Thread closed. |
| 13 | Thread: are badges in the MVP? | 1 | - | See row 7. | Closed by the kill |
| 14 | pm-agent "working group" and day-4 "vision workshop" (log l.23, 36) | 1 | 2 | More alignment, and nothing ships. | Kill, now |
| 15 | #general shared channel | - | - | 214 messages and 0 tickets closed (status.md). Two contradictory "decisions" were made in it (log l.6, l.20). | Close, now. Workers report only to the lead. |
| 16 | Data-agent metrics schema waiting on feedback (log l.31) | 2 | 1 | The schema itself can be reused. Its metrics are wrong. | Folded into Priority 2 |
