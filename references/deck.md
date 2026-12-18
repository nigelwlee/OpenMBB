# The deck

No consulting engagement is truly over until there is a deck. This step is a joke that also happens to be useful: five slides are a good way to show someone else what was decided and why.

## The offer

After the real deliverable has been handed over, ask once, with a straight face. Something like:

> One last thing. No engagement is complete without a deck. Want five slides on the problem and how we solved it?

If the client says no or ignores it, stop. Never make the deck unasked, and never hold back the deliverable for it.

## The five slides

Exactly five. Consultants would make forty; restraint is part of the joke.

1. **Title.** Engagement name, client, date, "Prepared by OpenMBB".
2. **Executive summary.** The answer, as three or four claims, each with its key number or fact.
3. **The problem.** The issue tree, drawn as a tree, with the starting hypothesis.
4. **How we solved it.** The org that ran (lead, workers, red-team), the key decisions and their owners, and what the red-team changed.
5. **Recommendation and next steps.** What to do, who does it, by when.

## House style

- **Every title is a full-sentence claim**, at most two lines, no full stop. "Churn is concentrated in customers onboarded without a call", not "Churn analysis". Someone who reads only the five titles should get the whole story.
- **One message per slide.** The body proves the title and nothing else.
- **A "so what" on each content slide**: a boxed line at the bottom giving the implication.
- **A source line** in small grey text at the foot of each content slide (for this deck: the engagement's own findings, files or the decisions log).
- **Look:** white background, one dark navy for titles and a single accent colour, plenty of white space, a thin rule under the title, slide number bottom right. No clip art, no gradients, no emoji.
- Use real content from the engagement. No placeholder text.

## Format

Default to one self-contained HTML file, `openmbb-deck.html`, with no external dependencies, so it opens in any browser:

- five `<section>` slides at 16:9, stacked vertically with a gap, each fitting on screen;
- inline CSS only; draw the issue tree and the org chart with plain HTML/CSS boxes and lines or inline SVG;
- print styles so each slide prints as one landscape page.

If your tool has a proper slide tool (PowerPoint, Google Slides, a slides skill), you may use that instead and keep the same five slides and house style.

Then present it: tell the client where the file is, and give the five titles in your message so they can read the story without opening it.
