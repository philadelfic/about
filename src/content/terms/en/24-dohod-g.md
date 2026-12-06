---
title: "Return G"
group: "osnovy"
order: 170
short: "\"The sum of the rewards for the episode with a decreasing weight: what the agent earned in the end.\""
confusion: "\"With the reward: the return is a sum, the reward is one number for one step.\""
where:
  - title: "Topic 02. Return and discounting"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 05. Monte Carlo: waiting until the end of the episode"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

How much has accumulated over the whole episode: all the rewards in a row, but each with its own weight — the further from the current moment, the smaller.

$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots
$$

Read term by term: G_t — the return computed starting from step t; r_{t+1}, r_{t+2}, r_{t+3} — the rewards for the next steps; γ — the discount factor, and each next reward weighs γ times less than the previous one.

## What it is for

By one reward of a step the routes cannot be compared: it will only say “so much was paid for this move”. The return gathers the whole remainder of the episode into one number — and this number can be compared: the route closer to the exit has a bigger return.

## How it looks here

Two routes from the lecture, computed by this formula: from S1 (S1 → S2 → S3 → S4 → S8 → S12, five steps) — the return 3.12, that is four steps of −1 with the weights 1, 0.9, 0.81 and 0.729 and the exit with +10 under the weight 0.6561; from S6 (S6 → S7 → S8 → a step into the wall, the agent stayed in place → with a slip down they went into S12; a slip is when the environment executes a different step, in our setup it happens with probability 0.1) — the return 4.58: −1 − 0.9 − 0.81 + 0.9³ · 10, that is three steps of −1 (the third — for the step into the wall) and +10 for entering the exit.

The values of the cells are computed by the same formula — it is the return from the cell to the end of the episode: one step from the exit (S8 and S11) — 10.00, because entering pays +10; further 8.00 (these are S4, S7, S10), 6.20 (these are S3, S6, S9), 4.58 (these are S2 and S5) and 3.12 at S1 in the far corner (five steps). The further to the exit, the smaller the value of the cell.

## Example

> The route from S6 at γ = 0.9: S6 → S7 → S8 → (right — a wall, the agent stayed in S8) → (a slip down — entering S12). The return: −1·1 − 1·0.9 − 1·0.81 + 10·0.729 = 4.58. Add up the same rewards without weights: −3 + 10 = 7 — the number matches none of the estimates of the course, because it ignores γ. Compare with the route from S1: −1·1 − 0.9 − 0.81 − 0.729 + 10·0.6561 = 3.12. The longer the way to the exit — the smaller the return: that is what G gathers the whole remainder of the episode into one number for.

## A frequent mistake

To add up the rewards without the weight: the result will be a number that matches no estimate in the course. And second — to expect the return in the middle of the episode: the exact G is known only when the remainder is walked, and while training goes on, an approximate estimate is used instead of it.
