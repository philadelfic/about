---
title: "The synchronous pass and the in-place pass"
group: "ocenivanie"
order: 100
short: "“Compute all the cells over the old table or rewrite on the go: two ways of one pass.”"
confusion: "“With asynchronous updates in code: ‘in place’ is exactly asynchronous updating, just under another name.”"
where:
  - title: "Topic 04. Two ways of one pass"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

Two ways to make one pass of estimates:

- **synchronous** — all the new values are computed over the old table, two tables are needed: the
  old and the new;
- **the in-place pass** — the new value is written immediately and used by the neighbours, one
  table.

## What changes because of this

In the in-place pass the information spreads faster: recomputed neighbouring cells already
participate in the counting. The limit is not affected — both ways converge to the same v_π (the
values of the states for the given policy) — but the speed and the intermediate numbers are.

## How it looks in our course

On the 3 × 4 maze for the “always right” rule synchronously it takes 16 passes, in place — 15–16:
the order of the walk barely matters, because the slip mixes everything and the cell looks at its
neighbours anyway. On stopping by the threshold the tables still differ (synchronously −2.85, in
place −2.92), and after full convergence both give −3.21.

In the code this is the difference between “assemble a new table and substitute” and “update the
values on the go”. The second variant is shorter, but it is easier to spoil if you forget which
values have already been recomputed.

## Example

> Computing S10 on an in-place pass under the “always right” rule (the walk over the cells in
> order). By the time the queue reached S10, the neighbour to the right S11 has already been
> recomputed and holds 6.20 — the fresh number goes straight into the formula: −1 +
> 0.9·(0.8·6.20 + 0.1·v(S6) + 0.1·v(S10)). The neighbours to the left are still old, with
> yesterday’s values. This way the table is updated “in a wave” following the order of the walk.
> The numbers: synchronously to the threshold θ = 0.1 — 16 passes and S6 stands at −2.85; in place
> — 15–16 passes and −2.92. The intermediate maps differ, the limit is the same: −3.21. And
> memory: the synchronous pass holds two tables, in place — one.

## Common mistake

Considering the in-place pass an error: the result converges to the same limit. Second — looking
for a difference between “in place” and the “asynchronous update” from code: it is one and the same
thing under different names; the only mistake is forgetting which values have already been
recomputed.
