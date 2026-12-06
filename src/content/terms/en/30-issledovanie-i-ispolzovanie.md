---
title: "Exploration and exploitation"
group: "osnovy"
order: 230
short: "“Try the new or take the proven: the second pair the whole course lives around.”"
confusion: "“With on-policy and off-policy: that is about whose policy we evaluate, not about choosing an action.”"
where:
  - title: "Topic 01. Explore or exploit"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
  - title: "Topic 05. How much exploration costs"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Two modes of the agent’s work (the agent — the one who makes decisions, the environment — the
world in which it acts): reach into the unknown or take the proven. **Exploration** — trying a new
action to learn more; **exploitation** — taking what already seems best. Too little exploration —
the agent gets stuck in a mediocre policy, too much — the reward goes to constant experiments.

## How it looks in our course

In the multi-armed bandit a “lever” is a choice variant with a fixed mean reward; in the session’s
reference there are three levers with means 0.3 / 0.8 / 1.3, the best — C with 1.3. The ceiling
(always the best lever) — a return of 1.30 and 100 % of the choices. The greedy policy gives 0.31
and 0 % of the choices of the best lever: it does not try the others, so their estimates do not
move and there is nothing to compare. The ε-greedy with ε = 0.1 — 1.12 and 76 %. The first number
in each pair — the mean return per sprint, the second — the share of the choices of the best lever.

## How much exploration costs

On the “cliff” variant in lecture 5 (the course’s own environment: the bottom row S9–S11 ends in a
fall, a step from the edge costs −100) the return of the greedy policy barely moves with ε — at
ε = 0.20 / 0.10 / 0.02 it is 3.30 → 3.32 → 3.32. Two columns are compared. “The return of the
greedy policy” — the agent plays already without random probes, the learned route gives 3.32. “The
return with ongoing exploration” — the same agent, but ε random steps remain in play too; on the
“cliff” every such step is a chance to fall for −100, hence −5.08. The difference of 8.40 is the
price of the ongoing exploration on this environment.

## Example

> An everyday one: lunch in the office. Exploitation — go to the usual canteen; exploration — once
> in ten days try a new place. A greedy person ended up in the first café they saw (the estimate
> 0.3) and never tries anything again: 0 % of the choices of the best place. An ε-greedy one
> spends every tenth lunch on probes, finds the café with 1.3 and lives on a return of 1.12
> against 0.31. The price of exploration — a tenth of the lunches “in the wrong place”; the gain —
> learning there is a place four times better nearby.

## Common mistake

Mixing exploration and exploitation up with on-policy and off-policy: the latter is about whose
policy we evaluate — the same one the agent plays with itself (on-policy) or a different one
(off-policy), see
[On-policy and off-policy](/about/en/students/mai/rl/terms/63-on-policy-i-off-policy/). Here it is
about the choice of the action itself: right now we take the best known or try at random.
