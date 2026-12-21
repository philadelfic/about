---
title: "On-policy and off-policy"
group: "ocenivanie"
order: 250
short: "“We learn about the same policy we act with — or about another: one is noisier, the other steadier.”"
confusion: "“With on-policy Monte-Carlo: on-policy exists without TD too, and off-policy exists without Q-learning.”"
where:
  - title: "Topic 05. A single policy: we learn about our own"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. A split policy: Q-learning"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 11. On-policy and off-policy"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
---

## What it is

A split into two things: the policy the agent (the one who makes decisions) **acts** with, and the
policy we **evaluate**.

- **on-policy (a single policy)** — we learn about the same policy we act with. Random exploratory
  steps land straight in the update target (see
  [The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)).
- **off-policy (a split policy)** — we act with one policy and collect estimates for another: for
  example, we learn the greedy one (always taking the best of what is available, see
  [Greedy policy](/about/en/students/mai/rl/terms/80-zhadnaya-strategiya/)) while walking with
  exploration (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## How it looks in our course

[SARSA](/about/en/students/mai/rl/terms/64-sarsa/) — on-policy: the target r + γ · Q(s′, a′),
where a′ — the action chosen by the same ε-greedy policy (ε — the share of steps given to chance,
see [ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)), with all its
randomness. [Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/) — off-policy: the target
r + γ · max Q(s′, ·), that is the best continuation it could have been, not the one the agent
made. Here r — the reward for the step, γ — the discount factor (the cut for the future),
Q(s′, a′) — the estimate of the pair “state, action”.

The numbers of the session: in Minesweeper 4 × 4 over a hundred thousand games Q-learning gives
96.8 % of wins, SARSA — 96.9 %, but SARSA’s table holds one and a half times more records:
110 558 against 64 923. SARSA’s exploration lands in the target: random moves are also written
into the table, hence more records. In Q-learning exploration does not land in the target — the
table stays more compact.

## Why split them

Off-policy lets you learn the optimal policy while acting with an exploratory one: our exploration
does not spoil the target, it does not land in it. On-policy is more honest — but it pays for its own
noise itself: in an environment where a random move costs dearly, this may make it more cautious.
Caution here is a testable hypothesis, not a property of the method (see
[Caution of SARSA](/about/en/students/mai/rl/terms/127-ostorozhnost-sarsa/)).

## Example

> The 3 × 4 maze, ε = 0.1. The same transition (S6, right, −1, S7). SARSA (on-policy): the target
> is what the ε-greedy policy will choose in S7; if a random move down to S10 came up, the target
> = −1 + 0.9 · V(S10) = −1 + 0.9 · 3.12 = 1.81. Q-learning (off-policy): the target does not
> depend on the agent’s move: −1 + 0.9 · max Q(S7, ·) = −1 + 0.9 · 6.2 = 4.58. SARSA’s exploration
> entered the target (1.81), Q-learning’s — did not: it is “another policy”, the estimates are
> collected for the greedy one.

## Common mistake

Mixing on-policy up with “without TD” (TD — training over temporal differences), and off-policy —
with “Q-learning”. On-policy exists without temporal differences too (on-policy Monte-Carlo), and
off-policy exists without Q-learning. This split is about whose policy is evaluated, not about the
formula.
