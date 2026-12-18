---
tags: [openmbb]
max_turns: 60
timeout_seconds: 1800
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

Build me a small command-line tool in Python called "splitwise-lite" for settling up shared trip expenses. Standard library only, no pip installs.

It reads a CSV of expenses with columns date, payer, amount, currency, split_between, note. split_between is a semicolon-separated list of names, or "all" for everyone who appears anywhere in the file. Amounts can be in different currencies; it takes a second small CSV of exchange rates to a base currency that I choose with a flag.

It should print each person's net balance and then the smallest set of payments that settles everything, and it can also write a markdown summary of the trip (total spent, per-person spend, biggest expenses) with a flag. Bad rows should be reported with their line number, not crash the tool. Money must not drift by a cent from rounding.

I want tests, a sample expenses file and rates file I can try it on, and a short README. I'm going offline, so don't wait on me: note any assumptions and carry on, and say yes on my behalf to anything you'd offer me at the end.
