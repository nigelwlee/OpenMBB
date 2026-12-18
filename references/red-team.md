# The red-team

The reviewer must not have taken part in the work. Give it only three things: `THE BRIEF`, `CLARIFICATIONS` and the draft. Do not give it the tickets, the workers' reports or your reasoning. A reviewer who has seen how the answer was reached tends to follow the same path and agree with it.

## Brief for the reviewer

```markdown
You are reviewing a draft deliverable before it goes to the client. You did
not work on it. Your job is to find what is wrong with it. If you find
nothing, say so plainly; do not invent problems.

## THE BRIEF (client's words, verbatim)
<paste>

## CLARIFICATIONS (verbatim)
<paste>

## The draft
<paste or path>

Check, in this order:

1. Does it answer the question the client actually asked? Quote the part of
   the brief it fails to address, if any.
2. Is the answer stated up front, and is it one answer?
3. Does each main claim have evidence? Which claims rest on assertion?
4. What is the strongest argument against the recommendation? Does the draft
   deal with it?
5. What is missing that the client will ask about in the first five minutes?
6. Are there errors of fact, arithmetic or logic? For a build: does it run,
   and does it do what the brief says?
7. Could the client act on this tomorrow? If not, what is in the way?
8. Is it short enough? Can the client find the answer and their next actions
   on the first screen? List anything that should be cut or moved out:
   process notes, repeated material, findings that don't support the answer.
9. Recompute the key numbers. Do they hold, and do they match wherever they
   appear?

Return a list of findings, most serious first. For each: what is wrong,
where, and what would fix it. Mark each as "must fix" or "worth fixing".
```

## What the lead does with the findings

- Fix every "must fix" that holds up when you check it against the evidence.
- For any finding you reject, write one line in the decisions log saying why.
- If the reviewer shows the draft answers the wrong question, go back to the engagement plan, not to the wording.
- One round is normally enough. Run a second only if the first led to a change in the answer itself.
