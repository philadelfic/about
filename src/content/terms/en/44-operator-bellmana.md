---
title: "The Bellman operator"
group: "ocenivanie"
order: 50
short: "“A transformation of a table into a table: one pass of estimates. It converges while γ is less than one.”"
confusion: "“With the Bellman equation: the equation — about one state, the operator — about the whole table at once.”"
where:
  - title: "Topic 04. Why the iterations can be believed"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. Iterative evaluation"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

The Bellman operator T — the rule of recomputing the table of estimates: we take the old table and
get a new one where every cell is recomputed by the Bellman equation.

$$
v_{k+1} = T v_k
$$

In words: $v_k$ — the table of estimates after the k-th pass, $v_{k+1}$ — after the next one, T —
the operator, that is “we recompute the whole table anew by the Bellman equation”. One application
of T — one pass. The Bellman equation says how to recompute one state; the operator does the same
for all of them at once.

## Why it is convenient

The rule is one, the table is rewritten in full, and convergence can be proven for the operator: it
contracts the distances between estimates — that is, two different tables after a pass become
closer to each other (see
[Contraction](/about/en/students/mai/rl/terms/45-szhatie/)) — and has a single fixed point (see
[Fixed point](/about/en/students/mai/rl/terms/46-nepodvizhnaya-tochka/)). So “evaluate a policy” is
“compute until the table stops changing”.

## How it looks in our course

The 3 × 4 maze: the table of state values — 12 numbers. A pass over the Bellman rule rewrites all
11 playable cells at once; the exit has no row, its value is set (+10) and does not change from
pass to pass; the Q table of 44 cells (11 playable cells × 4 actions; the exit has no row) — the
same idea, just more cells.

## Example

> Apply T to a table of zeros (“we know nothing”). The pass rewrites all 11 cells by the Bellman
> equation: numbers appear by the exit right away — S11 = 6.20 (0.8 leads into the exit with its
> set +10), S8 = −0.10 (straight — a wall, and only the slip of 0.1 carries into the exit), the
> other cells at −1. Apply T once more: the table has become different — S10 = 3.28, S7 = −0.60,
> S11 = 6.67, the far corner has grown to −1.90. Note: the exit stayed +10 — T does not touch it,
> it is a constant of the task. Every pass — one application of the operator: T rewrote the table
> in full, having “solved” nothing in advance.

## Common mistake

Mixing the operator up with the equation: the equation — about one state, the operator — about the
whole table at once. And thinking that “the Bellman operator” is something from the world of
neural nets: here it works with a table of estimates.
