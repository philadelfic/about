---
title: "Contraction"
group: "ocenivanie"
order: 60
short: "“A property of the operator: the difference between two estimates per pass is multiplied by at most γ — at γ = 0.9 that is a contraction of at least 10 %.”"
confusion: "“With ‘decay’: contraction is about different estimates against each other, not about the weight of a parameter.”"
where:
  - title: "Topic 04. Why the iterations can be believed"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

Contraction — a property of the Bellman operator: the difference between any two estimates after
one pass is multiplied by at most γ — at γ = 0.9 it contracts by at least 10 %. γ — the discount
factor; in the maze of the course γ = 0.9.

$$
\|Tv - Tw\| \le \gamma \|v - w\|
$$

In words: v and w — two different tables of estimates, Tv and Tw — what will come out of them
after one pass; ‖·‖ — “the largest difference over the cells”. The right side — the difference
between the tables before the pass, the left — after it.

## Why it is needed

It is exactly the contraction that guarantees the iterations converge: two estimates, however far
apart at the start, become arbitrarily close after passes. The larger γ, the weaker the contraction
and the slower the iterations converge.

## How it looks in our course

At γ = 0.9 the difference per pass is multiplied by at most 0.9 — it falls by 10 % per pass; at
γ = 0.99 — by at most 0.99, only 1 %: over one pass it is barely noticeable, hence many passes are
needed. (Ten and a hundred are not about contraction but about the horizon 1/(1−γ): how many steps
ahead the agent “sees”.) On the 3 × 4 maze the evaluation of the “always right” policy at γ = 0.9
and the threshold θ = 0.1 converges in 16 passes, while at γ = 0.99 the same evaluation requires 42
passes: the contraction is too weak, and in a continuing task with γ = 0.99 the counting would
take very long.

## Example

> Let us check the contraction on two tables. v — zeros, w — the table after the first pass of
> “always right”. The largest difference over the cells: ‖v − w‖ = 6.20 (cell S11). Apply the
> operator to both and measure the difference again: ‖Tv − Tw‖ = 4.28. The bound promises no more
> than 0.9 · 6.20 = 5.58 — we fit with a margin (it contracted 1.45 times, the bound promised at
> least 1.11). Further the difference keeps being multiplied by about 0.9: 4.28 → 2.92 → 0.73 →
> 0.48 → … → 0.09 on the 16th pass. That is why at γ = 0.99 the contraction “barely breathes” —
> only 1 % is removed per pass, and the same evaluation requires 42 passes instead of 16.

## Common mistake

Mixing contraction up with the decay of neural net parameters: contraction is about different
estimates against each other, not about weights. And second: contraction does not mean the
iterations reach the limit in a finite number of steps — they walk towards the limit but never land
exactly on it.
