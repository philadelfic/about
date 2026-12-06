---
title: "The measure of movement and the stopping threshold"
group: "ocenivanie"
order: 110
short: "“max|Δ| — the largest change of an estimate per pass; by it they decide when to stop counting.”"
confusion: "“With the ‘residual error’: the measure of movement — what changed now, the residual error — how much will still remain.”"
where:
  - title: "Topic 04. When to stop"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

The measure of movement max|Δ| — the largest change of an estimate in one pass, over all the cells
at once. Δ — the change of the estimate in one cell, max — the largest of them. The stopping
threshold θ — the boundary below which the changes are considered negligible.

## Why it is needed

The iterations never end, so a decision is needed: stop when the table has stopped changing
noticeably. Usually it is done like this: while max|Δ| > θ, make another pass.

## How much it costs

The residual error of a stopped estimate does not exceed γ/(1 − γ) · θ, where γ — the discount
factor. At γ = 0.9 that is 9θ: with a threshold of 0.1 the estimate can differ from the limit by
almost 0.9. Hence the rule: the threshold is chosen not “by eye” but from the precision that is
needed.

On the 3 × 4 maze the “always right” rule at θ = 0.1 converges in 16 passes, at θ = 0.01 — in 32,
at θ = 0.001 — in 48: every tenfold refinement of the threshold costs the same +16 passes.

## Example

> Three stops of one rule (“always right”). Threshold θ = 0.1: we stop on the 16th pass — the last
> change is 0.09. Threshold θ = 0.01: 32 passes. Threshold θ = 0.001: 48. Every tenfold refinement
> — plus 16 passes, the price is known in advance. And remember the residual error: a stop at
> θ = 0.1 guarantees only “no further than 9θ = 0.9 from the limit” — in S6 the real error is 0.36.
> Want a map differing from the limit by no more than 0.1? Take θ = 0.01 (the bound 0.09), not
> “sixteen passes and done”.

## Common mistake

Mixing the measure of movement up with the residual error: the measure — what changed now, the
residual — how much will still remain. And second: judging convergence by the change of one cell.
The measure is the maximum of the changes over all the cells at once: one “hot” cell can twitch
while the others are already calm, and the other way round — the calm of one cell does not mean the
table has stopped.
