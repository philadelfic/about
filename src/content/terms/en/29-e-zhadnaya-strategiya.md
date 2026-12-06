---
title: "The ε-greedy policy"
group: "osnovy"
order: 220
short: "“With probability ε — a random action, otherwise the best known: the price of curiosity.”"
confusion: "“With the ‘greedy policy’: the greedy one always takes the best, the ε-greedy — almost always.”"
where:
  - title: "Topic 02. The ε-greedy policy"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Session 7. ε — the share of random probes"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

A rule with an element of chance: with probability ε the agent takes any action, in the remaining
cases — the best known. ε — the share of steps given to chance. At ε = 0.1 nine steps out of ten
go by the best estimate, and the tenth — at random, in any of the four directions. The price of
curiosity: without random probes the agent gets stuck on the first solution it finds and never
learns there was a better option.

## How it looks in our course

In Minesweeper 4 × 4 with α = 0.1 (α — how strongly the estimate follows the target): ε = 0.01
gives 97.8 % of wins, ε = 0.1 — 96.8 %, ε = 0.3 — 88.2 %. Few probes — the field is not covered,
the agent sits in its habits; many probes — a third of the games go at random, and the table
learns randomness.

## How much it costs

On the “cliff” variant in lecture 5 (the course’s own environment: the bottom row S9–S11 ends in a
fall, a step from the edge costs −100) Q-learning at ε = 0.20 fell 201 times, at ε = 0.10 — 96, at
ε = 0.02 — 22, while the return with the ongoing exploration rose from −12.19 to +1.33 — the
greedy play without probes holds 3.30–3.32. Q-learning is training over experience in which the
table of estimates Q is filled step by step (see
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)). Explore less — pay less, but you
might never meet the dangerous place either.

## Example

> An everyday one: ε = 0.1 — “nine lunches out of ten in the proven canteen, the tenth — at
> random”. In the bandit of the session, lever C with a mean of 1.3 is the proven place. The
> greedy agent tries lever A (≈0.3), it is “better” than the untouched ones with their zeros, and
> gets stuck forever: 0 % of the choices of the best lever, a return of 0.31. The ε-greedy spends
> every tenth step on probes, learns about C, and reaches a return of 1.12 with 76 % of the
> choices of the best lever. The difference 1.12 − 0.31 = 0.81 — the salary of curiosity: without
> random probes the estimates of the untouched levers never move.

## Common mistake

Mixing the ε-greedy policy up with the greedy one: the greedy always takes the best, the
ε-greedy — almost always. And the second mistake — reducing ε to zero in one step: at zero the
danger will never be met.
