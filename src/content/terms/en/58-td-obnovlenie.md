---
title: "The TD update"
group: "ocenivanie"
order: 200
short: "“The rule ‘estimate = estimate + α × (target − estimate)’: one line where the training lives.”"
confusion: "“With ‘bootstrapping’: bootstrapping is about the target, the TD update — about the whole formula.”"
where:
  - title: "Session 7. The Q table and the TD update"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 8. The TD formula and the three pillars"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The rule by which the estimate is pulled towards the target:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\bigl[\, r + \gamma \max_b Q(s',b) - Q(s,a) \,\bigr]
$$

Read term by term:

- on the left — the new estimate of the pair “state s, action a”;
- in brackets — the TD error (see [TD error](/about/en/students/mai/rl/terms/05-td-oshibka/)):
  how far the target diverged from what we expected;
- r — the reward for the step, γ — the discount factor (how far ahead we look);
- max_b Q(s′, b) — the best of the action estimates in the next state s′;
- α — the share of the difference taken into the estimate in one step (see
  [α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)).

## How it looks in our course

Minesweeper 4 × 4 (γ = 1, the game is short): a cell had an estimate of 0, you opened it and
reached a win (+1) — with α = 0.1 the new estimate is 0.1. You stepped on a mine (−1) with
α = 0.9 — the new estimate is −0.9. For a table this is literally the correction of a single cell.

## Why it matters

This is the basic rule of training: the other methods differ from it only in how the target is
computed. Q-learning comes out of it (see
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)), and SARSA (the only difference —
the target), and DQN (not cells but weights are updated, and the target is computed by a target
net, see [Target net](/about/en/students/mai/rl/terms/09-celevaya-set/)).

## Example

> The 3 × 4 maze (γ = 0.9, a step costs −1). The estimate Q(S6, right) is still zero. The agent
> stepped right, got −1 and ended up in S7, where the best of the action estimates is 6.2. Target:
> y = −1 + 0.9 · 6.2 = 4.58. TD error: δ = 4.58 − 0 = 4.58. With α = 0.1:
> Q(S6, right) ← 0 + 0.1 · 4.58 = 0.46. One cell was corrected — and it already holds both the
> fact (−1 for the step) and the belief in the neighbour (6.2).

## Common mistake

Mixing the TD update up with the TD target: the target is y, the update is the whole line. And
second: carrying the tabular update over to a net literally — for a net it is a semi-gradient step
over the squared error (see
[Loss function and the semi-gradient step](/about/en/students/mai/rl/terms/99-funkciya-poter-i-polugradientnyy-shag/)),
not a cell correction.
