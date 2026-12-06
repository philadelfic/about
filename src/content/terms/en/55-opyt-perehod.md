---
title: "Experience (a transition)"
group: "ocenivanie"
order: 160
short: "“A recorded step (s, a, r, s′): four numbers the training is assembled from.”"
confusion: "“With an ‘experience buffer’: one transition is experience, the buffer is the warehouse where many of them lie.”"
where:
  - title: "Topic 05. Instead of a model — experience"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Experience (a transition) — a record of one step of the agent (the one who makes decisions) as a
quadruple

$$
(s, a, r, s')
$$

where s — where it was, a — what it did, r — how much it got for that, s′ — where it ended up. The
whole training over experience is built on such quadruples.

## Why record them

Every transition is one “data point” for an estimate. They can be recorded once and replayed many
times: that is how the [Experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/) works
in DQN — the training where a neural net replaces the table of estimates: the last hundred
thousand steps lie in memory and are reused.

## How it looks in our course

In the code, a transition is what `step(action)` returns: an observation, a reward, an end flag.
In the Q table, one cell — the pair (s, a) — is corrected by a transition.

In our 3 × 4 maze an ordinary step costs −1, and the value of the exit itself is set to +10: a
transition into the exit ends in the terminal state S12, and the target for it is computed
separately (see [[link|Terminal state]]).

## Example

> Two transitions from the same maze. An ordinary one: the agent stands in S6, makes “right”, the
> slip carries it down — the record (S6, right, −1, S10): four numbers out of which the correction
> of the cell (S6, right) will be assembled. A terminal one: the agent in S11 makes “right” and
> ends up in the exit — the record (S11, right, −1, S12). S12 has no estimate of its own, so the
> target of such a step is computed not over a neighbouring cell but over the set value of the
> exit: −1 + 0.9·10 = 8.00. If you forget this and substitute “the estimate of the next state”,
> the terminal state does not exist — there would be nothing to correct, and the step into the
> exit would be underrated.

## Common mistake

Mixing experience up with the experience buffer: one transition is experience, the buffer is the
warehouse where many of them lie. And second — forgetting the terminal transition: it has no next
state, so the target takes not the estimate of the next cell but the value of the exit itself: in
our maze it is +10, and the target of a step into the exit equals −1 + 0.9 · 10 = 8.00 (more
detail — on the page [[link|Terminal state]]).
