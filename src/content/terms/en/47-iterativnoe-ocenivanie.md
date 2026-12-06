---
title: "Iterative evaluation"
group: "ocenivanie"
order: 80
short: "“Computing the estimate pass by pass, substituting the previous result for the unknown future.”"
confusion: "“With ‘full enumeration’: enumeration is one exact table, iterations are the road to it step by step.”"
where:
  - title: "Topic 04. Iterative evaluation: substituting the past"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. The passes on the maze"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

Iterative evaluation — obtaining the estimate of a policy by successive approximations: the result
of the previous pass is substituted into the right side of the Bellman equation (see
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/)), pass by pass. We
start from zeros — “we know nothing about anything” — and every pass brings the table closer to
the limit.

## How it looks in our course

The 3 × 4 maze: the table starts as zeros. After the first pass numbers appear next to the exit —
in cell S11 next to the exit it is 6.20, in cell S8 above the exit −0.10, while the other cells
stand at −1: the price of a step is always charged, even when the step runs into a wall. On the
second pass the second “wave” arrives: S10 = 3.28 and S7 = −0.60, the far corner — −1.90. After the
second pass the numbers appear at a distance of two steps, and so on. Every pass moves the
information no further than one step from the source, so the table “fills up” from the exit
outwards.

## Why it is needed

Full enumeration is impossible: in the maze there are eleven playable cells and four actions per
cell — that is 4¹¹ ≈ 4.2 million different rules, and in a task with a million states the
transition matrix would take 10¹² entries. The iterations give the very same table in the limit,
but in parts and without enumeration.

## Example

> The second pass by hand. After the first pass only the numbers by the exit are alive in the
> table: S11 = 6.20, S8 = −0.10, the rest −1. We recompute S10 (the “always right” rule): straight
> we land in S11 → 0.8·6.20; the slip up — into S6 with the old −1 → 0.1·(−1); the slip down — into
> a wall, we stay in S10 with the old 0 → 0.1·0. Total: −1 + 0.9·(4.96 − 0.10 + 0) = 3.28. Note:
> S10 learned about the exit only because S11 learned about it on the previous pass — the
> information crawls through the maze one cell per pass. After 16 passes by the threshold θ = 0.1
> the table reaches the limit: v(S6) = −3.21.

## Common mistake

Waiting until the table “becomes exact”. It never will — the iterations are infinite. That is why
the process has a stopping threshold, and the result — a residual error. And second: mixing
iterative evaluation up with learning over experience (see
[Learning from experience (model-free)](/about/en/students/mai/rl/terms/54-obuchenie-po-opytu-bez-modeli/)):
the first computes over a model of the environment, the second learns from what actually happened.
