---
title: "GPI: generalised policy iteration"
group: "ocenivanie"
order: 140
short: "“The loop ‘evaluate the policy → improve greedily → evaluate again’ — what the whole training lives on.”"
confusion: "“With ‘value iteration’: GPI is the general loop, and value iteration is one of its versions with a maximum.”"
where:
  - title: "Topic 04. The loop: evaluate, improve"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. The fast form: max instead of the mean"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

GPI — generalised policy iteration: the loop “evaluate the policy → improve greedily → evaluate
again”. “Greedily” means that in every cell you take the action with the highest estimate (see
[Greedy improvement](/about/en/students/mai/rl/terms/51-zhadnoe-uluchshenie/)). While the greedy
step keeps changing the policy, the loop continues.

## How it looks in our course

On the 3 × 4 maze: computed the value table for the current policy → rewrote the choice rule to
the maximum → recomputed → and so on until the rule stops changing. Round by round, in cell S6:
round 0 — the “always right” rule, 159 passes and v(S6) = −3.21; round 1 — greedily down in
S1–S8 and right in S9–S11, 39 passes and 3.23; round 2 — the optimal rule, 35 passes and 3.40.
Three rounds in total — 233 passes, and the values never dropped anywhere.

A separate story from this is [Value iteration](/about/en/students/mai/rl/terms/48-iteraciya-po-cennostyam/):
there the equation has the maximum over actions built in from the start, and evaluation and
improvement happen in one step; it converges to v* — to the optimum.

## Why it is needed

This is the general frame for every method of the course: Q-learning ([Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)),
SARSA ([SARSA](/about/en/students/mai/rl/terms/64-sarsa/) — a move is evaluated by the same policy
the agent itself plays with) and DQN ([DQN](/about/en/students/mai/rl/terms/97-dqn/) — a neural
net instead of the value table) differ in how the target is computed, but all of them improve the
policy over its estimates. GPI explains why TD learning (learning from the step that actually
happened) works at all.

## Example

> Three rounds of GPI on the maze (the evaluation in each round is run almost to zero):
> — round 0: the “always right” rule → 159 passes, v(S6) = −3.21;
> — round 1: greedy over the estimate — down in S1–S8, right in S9–S11 → 39 passes, v(S6) = 3.23;
> — round 2: the optimal rule → 35 passes, v(S6) = 3.40; the greedy step no longer changes a
> single cell — stop.
> 233 passes in total, and the values never dropped anywhere. The meaning of the scheme is
> visible in the arrows: each round is “we measured the rule, fixed the worst cells”, and every
> round raises the minimum. And value iteration is the same arrow flattened into a single pass:
> 10 passes instead of 233 with the same answer of 3.40.

## Common mistake

Mixing GPI up with one specific algorithm. It is not an algorithm but a scheme: “evaluate” and
“improve” are two different steps, and in different methods they are implemented differently.
