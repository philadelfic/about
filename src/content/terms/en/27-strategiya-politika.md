---
title: "Policy"
group: "osnovy"
order: 200
short: "“The rule of choosing actions: from a state to an action, the same rule over the whole task.”"
confusion: "“With a ‘policy’ in the tournament of session 5: there a policy is a candidate algorithm, here — a mathematical rule.”"
where:
  - title: "Topic 02. The policy — the rule of choosing actions"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 03. The best policy: the maximum over actions"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

A policy (also called the strategy) — the rule by which the agent chooses an action. The agent is
the one who makes decisions, the environment is the world in which it acts and answers with
rewards. The rule is one over the whole task: one table for all cells at once. In different cells
it may prescribe different actions — “the same” refers to the table itself, not to the action.
Formally, a policy is a mapping of states to actions, π: which action to choose in state s. It is
convenient to picture it as a “states × actions” table where the cells hold the probabilities of
choice.

## Why it is needed

The policy is what we are ultimately looking for. Everything else in the course (values,
estimates, algorithms) is needed to find the policy, not the other way round. A greedy choice over
the estimate of a move gives it right away, without inventions: in every state take the action
with the highest estimate — see
[Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/).

## How it looks in our course

The 3 × 4 maze: the row of estimates for cell S6 (the numbers are computed with a slip, when the
environment does not always execute the step) — up 1.97 · left 1.97 · right 4.13 · down 4.13. The
maximum is 4.13, and the choice falls on “right” or “down”; when two estimates are equal, the
policy dictates the choice. This is a one-step approximation over the map without slips; the exact
values with slips are lower, and for the same S6 lecture 5 gives v*(S6) = 3.40 — see
[Policy evaluation and the optimum](/about/en/students/mai/rl/terms/42-ocenka-strategii-i-optimum/).
The kind of policy — deterministic or stochastic — is discussed on the page
[Deterministic and stochastic policies](/about/en/students/mai/rl/terms/28-determinirovannaya-i-stohasticheskaya-strategiya/).

## Example

> A policy — a “states × actions” table. For cell S6 of the maze the deterministic policy “always
> right” is the row π(·|S6): up 0 · left 0 · right 1 · down 0. The ε-greedy policy at ε = 0.1 —
> the same cell: up 0.025 · left 0.025 · right 0.925 · down 0.025 — with probability 0.9 we take
> the best “right”, and the probability 0.1 the lot splits evenly over all four actions
> (0.1 / 4 = 0.025). Over the row the sum is always 1 — that is exactly what “the policy stores a
> probability distribution” means. In another cell the same policy will have its own row — the
> table is one, the rows are different.

## Common mistake

Mixing the policy up with a “policy” in the tournament of policies of session 5: there a policy is
a ready algorithm with tuned parameters (the learning step, the far-sightedness, the share of
random probes), here — a mathematical rule of choosing actions. And the second mistake — thinking
that a task has one policy: there are many, and the agent’s job is to find the best one.
