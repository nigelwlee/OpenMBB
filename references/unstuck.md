# Unstuck

Something has been tried and isn't working. Don't add more effort on top of the stuck work, and don't restart blindly. Diagnose first; the fix depends on why it's stuck.

## 1. Recover the brief

Find the original request in the client's own words: the first message of the session, the original ticket, the kickoff doc. Save it verbatim as `THE BRIEF`. If it only exists as paraphrases, ask the client to restate it.

This step alone often exposes the problem: what the work is now aiming at and what the client asked for have quietly separated.

## 2. Diagnose

Read what was actually produced: the session or transcript, the diffs, the test results, the tickets, the messages. Look for these patterns.

### One agent or one session

| Symptom | What to look for | Failure |
|---|---|---|
| The same fix, tried again and again | Repeated edits to the same lines; "let me try another approach" with no new information | **Looping**: no new hypothesis, just retries |
| Every fix breaks something else | Tests that passed earlier now fail; fixes to the symptom, not the cause | **No line held**: nothing is checked before moving on |
| Long session, fuzzy goal | The latest messages no longer mention the original goal; the agent is solving a sub-problem it invented | **Lost the ask**: context bloat |
| The work keeps growing | Refactors, new abstractions, "while I'm here" changes | **Scope creep** |

### A team of agents

| Symptom | What to look for | Failure |
|---|---|---|
| Lots of activity, little output | Discussion vs finished work; shared channels; agents waiting on consensus | **Talking, not working** |
| Decisions made twice, reversed, or never made | Open questions with no named owner | **No owner** |
| Finished work that misses the point | Ticket wording vs `THE BRIEF`; where the meaning shifted | **The ask drifted** |
| Workers blocked on each other | Undocumented dependencies between workers | **Overlapping branches** |
| Status says "green" with nothing shipped | Activity metrics (messages, tickets opened) instead of results | **Status theatre** |

Write the diagnosis in three lines or fewer, each failure with one concrete piece of evidence: a quote, a line number, a test name.

## 3. Reset

- **Fresh context.** Don't carry a bloated, looping session forward. Write a short state file: `THE BRIEF`, what works (with evidence), what's broken (with the exact error), what's been tried and ruled out, and the next hypothesis. Work from that file, in a fresh session or agent if you can.
- **Keep or revert.** For each piece of existing work, check it against `THE BRIEF` and against the tests. Keep what passes. Revert what doesn't, or what breaks a constraint in the brief, rather than patching on top of it. In code, use version control to see exactly what the stuck session changed.
- **A new hypothesis before any edit.** For a loop, state what you now think the real cause is and the cheapest test that would prove it wrong. Run that test before changing code.
- **For a team:** close shared channels, give every open decision one owner, and cut agents with nothing on the priority list.

## 4. Hand over to the loop

Continue at step 2 of the loop (find the impact) over everything that survived the reset. The diagnosis goes on the client's sign-off screen, above the priorities and kill list.

In the deliverable, open with the result, then add the diagnosis in two or three lines so the client can avoid the same trap next time. Put reissued tickets and state files in their own files, not in the deliverable.
