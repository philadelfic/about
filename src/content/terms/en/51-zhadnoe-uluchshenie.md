---
title: "Greedy improvement"
group: "ocenivanie"
order: 120
short: "“Replace the policy with choosing the most valuable action in every cell: evaluation and improvement take turns.”"
confusion: "“With a ‘greedy policy’: a greedy policy is a rule, and greedy improvement is the step that leads to it.”"
where:
  - title: "Topic 04. Policy improvement: greedy over Q"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. The loop: evaluate, improve"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

Greedy improvement is the step where the policy is replaced by choosing the most valuable action
in every cell: instead of the distribution π(a|s) (the probabilities of choosing actions) you take
the maximum over q_π — the action values under the current policy.

## Why it is needed

Evaluation by itself changes nothing: it describes the policy, it does not improve it. To get
better, after evaluating you have to change the choice rule — and evaluate again. That is how the
“evaluate → improve” loop works ([GPI: generalised policy iteration](/about/en/students/mai/rl/terms/53-gpi-obobschennaya-iteraciya-po-strategiyam/)).

## How it looks in our course

In the maze, once the Q table is computed ([Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)),
the agent in every cell goes where the estimate is maximal. In cell S6 under the “always right”
rule (counted by the model with slip), that action has q = −3.21, and the best step is down,
q = 1.12: a gain of 4.33.

When estimates are equal, the course convention for the 3 × 4 maze applies: go right. This is not
arbitrary: without a shared rule two identical agents would pick different moves in such a cell
and split their routes.

## Example

> The q row for S6 under the “always right” rule (counted by the model with slip): up −6.27,
> down +1.12, left −3.97, right −3.21. The policy is currently doing the move worth −3.21 — while
> the best move is worth +1.12. Greedy improvement is one line per cell: “from now on, in S6 go
> down”. An immediate gain of 4.33; after the table is recomputed, v(S6) jumps from −3.21 to 3.23.
> Note: going down from S6 pays off because the slip of 0.1 pushes towards S10 and S11 — the cells
> with a nearby exit. The action estimate sees this; the state estimate V = −3.21 does not.

## Common mistake

Thinking that greedy improvement immediately gives the optimal policy. It only guarantees “no
worse than before” (see [The policy improvement theorem](/about/en/students/mai/rl/terms/52-teorema-ob-uluchshenii/));
the optimum is reached when there are no more improvements left: the loop has stopped.
