---
title: "Kinds of estimates: V, Q and the optimum"
group: "ocenivanie"
order: 350
short: "“A map of estimates: V(s), Q(s,a), v_π, v*, q* — what each of them measures.”"
confusion: "“With the ‘optimal policy’: v* and q* are numbers, the optimal policy is a rule of choosing.”"
where:
  - title: "Topic 03. The value of a state"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. The value of an action"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 04. One state — three different numbers"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

An estimate is a number saying how much a position or a move is worth. There are four kinds of
estimates, and mixing them up is the most common mistake in tasks about evaluation.

- **V(s)** — the value of a state: how much we get on average, ending up in state s (see
  [State value V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)).
- **Q(s, a)** — the value of an action: how much we get on average, making action a from state s
  (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)).
- **v_π(s) and q_π(s, a)** — the same quantities but computed for a specific policy π (π — the
  rule of choosing actions, see [Policy](/about/en/students/mai/rl/terms/27-strategiya-politika/):
  the letter π says “for this rule”).
- **v*(s) and q*(s, a)** — the same for the best of the possible policies (the star — “optimal”,
  see [Policy evaluation and the optimum](/about/en/students/mai/rl/terms/42-ocenka-strategii-i-optimum/)).

## Three numbers about one cell

Take cell S6 of the 3 × 4 maze (γ = 0.9 — the discount for the future, see
[Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/); a step costs −1, entering
the exit gives +10):

- **4.58** — the return of the lucky route without slips: three steps of −1 and the exit. The same
  number stands on the “value by distance” map (10.00 → 8.00 → 6.20 → 4.58 → 3.12 → 1.81 — by the
  number of steps to the exit), that is the map answers not “how much we earn along the way” but
  “how much the cell is worth”.
- **−3.21** — the estimate of the “always right” policy: the slips lead the wrong way.
- **3.40** — the honest answer of the equations, that is v*(S6): how much the cell is really worth.

All three numbers are correct — they simply measure different things. The first — what came out in
practice, the second — how much the chosen rule is worth, the third — how much the best rule would
be worth.

The estimate of the move itself differs from the return of the route when there is a slip: a step
from S6 to the right without a slip is worth 4.58 (to the left — 1.81), and with a slip — 4.13 and
1.97. The difference of 0.45 is the price of the slips for the step to the right: part of the
estimate goes into far-away cells. Important: 4.58 and 4.13 are computed over the distance map,
where the neighbours are rounded (6 and 3) — this is an approximation. Exact equations with slips
give lower: v*(S6) = 3.40, because slips lower the value of the neighbouring cells too.

## How they are connected

v_π(s) — the mean of q_π(s, a) with the weights π(a|s): the price of the cell as the mean over the
prices of the moves, taking into account how often the policy chooses them. And v*(s) =
max_a q*(s, a): take the best move, and you get the price of the cell under the optimal rule.

A move must be chosen by Q, not by V: the decision is made over an action, and V gives no answer
to the question “which move”.

## Example

> One cell S6 — four different numbers, and all of them correct. The policy “always right”:
> V(S6) = −3.21 — how much it costs to live by this rule. The best rule: v*(S6) = 3.40 — the
> boundary you can only reach with optimal play. The estimate of a move: q(S6, right) ≈ 4.13 over
> the distance map — how much a concrete step is worth. The return of the route “three steps right
> and the exit”: G = −1 − 0.9 − 0.81 + 0.729 · 10 = 4.58 — what actually came out in a game
> without slips. Four numbers answer four different questions — they must not be mixed up, and a
> move can only be chosen by Q.

## Common mistake

Reading v* as an achievable number and expecting the estimate to approach it: it is a boundary you
can reach for, not a result you will get by evaluating your own rule. And the second mistake —
considering v and q independent quantities: in the Bellman equation they go in a pair.
