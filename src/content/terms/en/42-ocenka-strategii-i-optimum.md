---
title: "Policy evaluation and the optimum"
group: "ocenivanie"
order: 30
short: "“v_π — how much a given rule is worth, v* — how much the best of the possible ones is worth.”"
confusion: "“With evaluation in general: evaluation is a measurement, not a search for the best; the optimum is the upper bound for a given policy, not the result of evaluating your rule.”"
where:
  - title: "Topic 04. One state — three different numbers"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. Policy evaluation"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 03. The best policy: the maximum over actions"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

Policy evaluation — the answer to one question: how much the agent (the one who makes decisions)
will get on average if it starts from state s and further acts by rule π. The rule π is the policy:
what to choose in every cell. The evaluation with the index π, $v_\pi(s)$, says: “this is what the
one who plays by this rule will get”.

$$
v_\pi(s) = \mathbb{E}_\pi\left[\,G_t \mid S_t = s\,\right]
$$

In words: 𝔼 — the mean over all randomness (both the choice of the action and the slip in the
environment), $G_t$ — the return, that is the rewards weighted by γ (γ — the discount factor: how
much far-away rewards are discounted), $S_t = s$ — “given that we stand in state s”.

The optimum — the same for the best of the possible rules: $v_*(s)$. The star — “optimal”: such
values are set by the rules of the environment and do not depend on which rule we are evaluating
right now.

## Four quantities about one cell

- $v_\pi(s)$ — the price of the cell under the given policy.
- $q_\pi(s, a)$ — the price of move a from this cell (a — an action).
- $v_*(s)$ — the price of the cell under the best policy.
- $q_*(s, a)$ — the price of move a under the best policy.

The ties: $v_\pi(s)$ — the weighted sum of $q_\pi(s, a)$ with the weights $\pi(a|s)$ (the
probabilities of choosing actions): the price of the cell as the mean over the prices of the moves
taking into account how often they are chosen. And $v_*(s) = \max_a q_*(s, a)$ — the maximum over
the actions: take in every cell the move with the highest value, and you get the optimal policy —
a rule of choosing, not a number.

## Three numbers about one cell

About cell S6 in the 3 × 4 maze (γ = 0.9, the exit +10, a step −1, slips 0.8 / 0.1 / 0.1) — three
numbers:

- **4.58** — the return of one lucky run without slips: three steps of −1 and entering the exit.
  This is the value “by the distance to the exit”, without slips taken into account.
- **−3.21** — the estimate of the “always right” policy. For “always left” it is almost everywhere
  −10 — the step runs into the boundary, the agent stays in place and still pays −1.
- **3.40** — the honest answer of the equations, that is $v_*(S6)$: how much the cell is really
  worth, if the slips are taken into account.

## Evaluation measures, the optimum bounds

Evaluation fixes nothing: it counts how much the rule is worth, and a good action is not visible
from it. The optimum — a bound for comparison: the maximum over all policies ($v_*$) coincides with
the estimate of a rule only for the very luckiest one. In S6 it is 3.40 against −3.21.

A common mistake — reading $v_*$ as an achievable number: it is a boundary you can reach for, not
the estimate of your rule. And the second — expecting a hint from the evaluation: the choice must
be made over q. The map of the quantities — on the page
[Kinds of estimates: V, Q and the optimum](/about/en/students/mai/rl/terms/73-vidy-ocenok/).

## Example

> One question — three answers. “How much is cell S6 worth?” A lucky run without slips (S6 → S7 →
> S8 → exit): −1 − 0.9 − 0.81 + 0.9³·10 = 4.58. The rule “always right” with slips: −3.21. The best
> of the possible rules: 3.40. The difference between the second and the third number — 6.61, and
> that is the price of the rule itself: the same cell can cost minus three and a half or plus three
> and a half depending on HOW you move from it. Evaluation measures the current rule (−3.21), the
> optimum shows the ceiling (3.40), and the work of closing the gap is done by greedy improvement.
