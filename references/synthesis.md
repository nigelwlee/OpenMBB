# The synthesis message

Every run ends with one message to the client, whatever the size of the work and whether or not a deliverable file exists. It is what a partner would say in the lift after the meeting: the whole situation in under a minute.

## Structure

Three parts, in this order. Each is two to four bullets.

**Situation.** What the client asked for and where things stand. Facts both sides already agree on.

**Complication.** What got in the way: the finding that changes the picture. This is the "so why wasn't it done already".

**Resolution.** What is now fixed or decided, what the client does next (who, by when), and what was dropped.

Open with a one-line headline that states the answer. Close with the one decision or action you need from the client, if there is one.

## Length and form

- Under 150 words. If it runs longer, cut; the detail belongs in the deliverable.
- Bullets, one idea each, no sub-bullets.
- Numbers wherever you have them: minutes, dollars, test counts, dates.
- Name things the way the client does. No internal codes or file-hopping.

## Voice

Write like a senior consultant who respects the reader's time: direct, specific, calm. Plain words, short sentences, active voice. State the finding, not the effort behind it.

Avoid the tells that make text read as machine-written:

- Openers and closers: "Great question", "I'd be happy to", "Certainly", "Here's a summary", "I hope this helps", "Let me know if you have any questions".
- Filler and hedges: "it's worth noting", "it's important to", "essentially", "in order to", "robust", "leverage", "delve", "streamline", "comprehensive", "seamless".
- Reflexive structure: "not just X, but Y", rule-of-three lists for rhythm, a bolded label on every bullet, a summary that repeats the message.
- Punctuation and decoration: em dashes, emoji, exclamation marks, headers inside a short message.
- Narrating process: "I analysed", "I then reviewed". Say what you found.

Professional, not casual: no slang, no jokes, no "heads up", no first names for the client's staff unless the client uses them.

## Example

**Headline:** Coupons failed because one in-memory list outlived each order. Fixed, tested, ready to deploy.

**Situation**
- Customers reported coupons that "sometimes" did not apply at checkout.
- The previous agent spent an hour on rounding and made the suite worse.

**Complication**
- The cause was a shared default in `checkout()`: any code used once was skipped on every later order until restart.
- The rounding changes broke finance's half-up rule, and one failing test had been skipped rather than fixed.

**Resolution**
- Each order now gets its own list. All 7 tests pass, including a new one that reuses a code across two orders.
- The rounding changes and the skip are reverted.
- You: review the two-file diff and restart checkout. Codes already used live in memory until then.

**Decision for you:** confirm coupons are one use per order, not per customer.
