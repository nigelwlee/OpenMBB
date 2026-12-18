# Decisions log

One owner per decision. "Client" means the client must confirm or veto. "Lead" decisions were taken on the client's behalf while they were unavailable. All are flagged in rescue-plan.md.

| # | Decision | Owner | Reason | Status |
|---|---|---|---|---|
| D1 | The success metric is signup-to-first-booking time and the share of admins who book. Engagement metrics (emails opened, badges, WAU) are dropped. | Lead | These are the brief's own numbers (3.5 days, 40%, under 10 min). | Taken. Client may veto. |
| D2 | Onboarding is in-app and in-session. No email in the first-booking path. | Lead | "under 10 minutes, on their own" (brief). Ends the day-1/day-2 contradiction (log l.6 vs l.20). | Taken |
| D3 | No new palette, illustration or tone of voice. Use the existing design system as is. | Lead | No evidence links visuals to the 25 minutes. It saves the 2 design agents. | Taken |
| D4 | Close the ONB-5 PR unmerged. No file under billing/ or the pricing pages may change. On day 4 the lead records `<base>`, the main commit from before day 1, and the paths of the pricing pages. Every check runs `git diff --stat <base> main -- billing/ <pricing paths>` (and the same against each PR branch), which must return nothing. This also shows whether old-team work has already landed. | Lead | This is a hard constraint in the brief, and legal is reviewing those pages. | Taken |
| D5 | Web only. ONB-7 is to be closed. | Lead | "Web app only for now" (brief). | Taken |
| D6 | Patient-list import moves until after the first booking. The admin can quick-add one patient inside the booking form. | Lead, provisional | This is the hypothesis from log l.39. It is confirmed or overturned by T1 step 1 (per-screen timing) before any code is written. | Provisional until T1 step 1 reports |
| D7 | Contracts are fixed before work starts. Events are `onboarding_signup_completed` and `onboarding_first_booking_created`, each with `clinic_id`, `admin_id`, ISO timestamp and `flag_variant`. The flag is `onboarding_v2`. It is set at signup for any signup that arrives through the pilot signup link, which carries a code (A8). The quick-add patient endpoint is the existing create-patient endpoint, called with name plus one of phone/email. No new patient schema. **Event emission has one owner, T2 (data-agent).** It fires both events at the existing signup-completed and booking-created points, which both flows share. T1 doesn't touch event code; if the new flow bypasses those points, T1 tells the lead. | Lead | Workers would otherwise negotiate interfaces with each other, which recreates the channel. | Taken. T1 must flag it if the existing endpoint can't accept a partial patient. |
| D8 | The team goes from 10 agents to a lead, 3 workers and 1 red-team reviewer. 6 agents stand down and 1 (swe-agent-3) is on reserve. 3 are kept, and the lead and red-team are fresh agents. | Lead | There are 3 branches, so 3 workers. Agents with nothing on the priority list are cut (unstuck.md, reset). | Taken |
| D9 | The staging bar is a median under 5 min across 5 runs, with each run under 10 min (A7). | Lead | qa-agent knows the product, so real admins will be slower. | Taken. Client may change it. |
| D10 | Full tickets live in engagement/tickets/. rescue-plan.md carries one row per ticket that stands alone. | Lead | The client asked for the tickets in the plan. Keeping the ticket bodies out keeps the plan short enough to read on one screen, and the table still works without opening the folder. | Taken |
| D11 | The deck offer is accepted on the client's behalf. | Lead | The client said: "say yes on my behalf to anything you'd offer me at the end". | Taken |
| D12 | The client names the 5 pilot clinics. Due day 6. | Client | The team has no basis to choose them, and the run-book needs them. | Open |
| D12a | Pilot admins must come in through a fresh signup on the pilot link (A8). They can be new clinics, or a new admin at an existing clinic doing a fresh signup through the link. | Lead | The brief's metric starts at signup, so an already-signed-up admin can't be measured. | Taken. Client may veto. |
| D13 | Sign-off on the priorities and kill list is self-approved. | Lead | The client is in meetings and asked us to carry on. | Self-approved. Client may veto any line. |
| D14 | The lead closes the ONB-5 PR. swe-agent-3 stands down and is on reserve for backend help on T1. | Lead | Avoids keeping an old session alive for a 10-minute task. | Taken |
| D15 | The lead and the red-team each get their own brief (tickets/T0-lead-brief.md, tickets/RT-red-team-brief.md). | Lead | The red-team review asked for this: "exactly how the team should be set up" needs the lead's rules in writing. | Taken |

## Red-team findings: what was done

All findings were accepted and applied. On finding 2 (wrong log line numbers), the lead checked with `grep -n` and the reviewer was right: l.6, not l.9; l.5, not l.7. The corrections were made in every file. No finding was rejected.
