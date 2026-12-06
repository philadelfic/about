---
title: "The Bellman equation"
group: "ocenivanie"
order: 40
short: "“The tie of the value of a state to the values of the next ones: what makes an estimate a recursion, not a ready answer.”"
confusion: "“With the ‘Bellman optimality equation’: the same equation but with a maximum over actions instead of the mean.”"
where:
  - title: "Topic 03. The equation for the value of a state"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. The equation for the value of an action"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

The Bellman equation — the rule by which the values are computed through one another: the value of
a state is expressed through the values of the next states. For the state:

$$
v_\pi(s) = \sum_a \pi(a|s)\, \sum_{s', r} p(s', r \mid s, a)\, [\, r + \gamma v_\pi(s') \,]
$$

For the action:

$$
q_\pi(s,a) = \sum_{s', r} p(s', r \mid s, a)\, [\, r + \gamma v_\pi(s') \,]
$$

Notation: s — the state (the cell), a — the action (the move), s′ — the state we ended up in, r —
the reward for the step, γ — the discount factor, π(a|s) — the probability of choosing action a in
state s, p(s′, r | s, a) — the probability of getting reward r and ending up in s′ after move a
from s.

The formula must be read term by term: we enumerate all the possible moves (the sum over a), for
every move — all the possible outcomes of the environment (the sum over s′ and r), and for every
outcome we add the reward r to the discounted value of the next state γ·v_π(s′). In the first
formula the moves are taken with the policy weights π(a|s) — this is the mean over the rule; in the
second the move a is already fixed, so there are no weights.

## Why it is needed

It is not a ready answer but a recursion: on the right there is again an unknown value. So the
estimate is obtained by iterations — the right side substitutes the previous result (see
[Iterative evaluation](/about/en/students/mai/rl/terms/47-iterativnoe-ocenivanie/)). TD training
(training that corrects the estimate by the fact of the step that happened) and value iteration
(see [Value iteration](/about/en/students/mai/rl/terms/48-iteraciya-po-cennostyam/)) both grow out
of this equation.

In numbers it is visible why iterations are needed (the 3 × 4 maze, γ = 0.9, a step −1): one step
from S6 to the right — q = −1 + 0.9 · (0.8·6 + 0.1·3 + 0.1·6) = −1 + 0.9·5.7 = 4.13. In brackets —
the rounded values of the neighbours from the distance map of topic 03: on the right S7 = 6.20, on
top S2 = 3.12, below S10 = 6.20 (rounded to 6, 3 and 6). 4.13 was computed with slips; without
slips the same step would cost 4.58. This is a computation over the map: for the “always right”
rule the values of the neighbours are different, and the same step to the right costs −3.21 — both
numbers are correct, just for different tables.

## An important difference

If instead of the mean over the policy you put the maximum over the actions, you get the equation
for the optimal policy — that is exactly value iteration. With a policy — the equation for an
arbitrary policy: it describes the evaluation of a given rule.

## Example

> Computing q(S6, right) by hand over the formula. The first term: the sum over the outcomes of
> the slip. Straight (0.8) we end up in S7, sideways (0.1 + 0.1) — into S2 on top and S10 below.
> Take the values of the neighbours from the distance map: 6.20; 3.12; 6.20 — round to 6, 3, 6.
> Mix: 0.8·6 + 0.1·3 + 0.1·6 = 5.7. The second term: the reward for the step −1 and the discount
> γ = 0.9: q = −1 + 0.9·5.7 = 4.13. With the exact values of the map (6.20; 3.12; 6.20) it comes
> out −1 + 0.9·5.90 = 4.30 — the divergence from 4.13 is only because of the rounding. Bottom
> line: one move from one cell is computed in one pass of the formula; to get the whole table, such
> a computation is repeated for every cell, and the unknown values of the neighbours are taken from
> the previous pass — that is already iterative evaluation.

## Common mistake

Mixing the equation for the state and for the action: in the first case there is the policy weight
π(a|s), in the second — there is not. And reading the equation as a ready table: it gives no
numbers, it sets the rule by which the table is computed.
