---
title: "The four questions of an agent"
group: "osnovy"
order: 70
short: "\"The frame of any agent of the course: estimate a move, get a row, pick a move, walk an episode.\""
confusion: "\"With the “three files” of lab 1: the files are where the code lives, the questions are what the code must be able to do.\""
where:
  - title: "Session 2. An agent: four questions — four functions"
    href: "/en/students/mai/rl/seminars/02-iz-lekcij-v-kod/"
  - title: "Session 2. Three files: environment, agent, run"
    href: "/en/students/mai/rl/seminars/02-iz-lekcij-v-kod/"
---

## What it is

The four questions that any agent of the course — the one who makes decisions — must be able to answer, and exactly four functions in the code:

1. **How to estimate a move** — the reward for a step plus the future with weight γ (γ devalues distant rewards): `q_value`.
2. **How to get a row** — run the estimate over all the actions and assemble them together: `row`.
3. **How to pick a move** — greedily (the best estimate is taken) or ε-greedily (sometimes at random, ε — the share of random probes): `act`.
4. **How to walk an episode** ([Episode](/about/en/students/mai/rl/terms/21-epizod/)) — a move, the answer of the environment, the return with weight γ, and so on to the end: `run_episode`.

## How it looks here

The q row (four move estimates from one cell) for cell S6 on the rounded value map: ↑ 1.97 · ↓ 4.13 · ← 1.97 · → 4.13; for S7: ↑ 3.77 · ↓ 5.93 · ← 3.77 · → 5.93. It is a study computation on an ideal map; the exact estimates with slips will appear later and will be different: for the strategy “always right” in S6 they are negative — it keeps running into the right wall. On equal estimates it was agreed to go **right** — otherwise two identical agents would take different routes and the numbers would stop being comparable.

## What it is for

It is not a study formality but a frame. In lab 1 (tic-tac-toe) the questions are the same, only the contents of the answers change. In DQN — the variant where the memory of the agent is not a table but a neural net — exactly one line changes: instead of `self.table[(s, a)]` — `self.net(state_tensor)`, and all the rest of the training stays the same.

## Example

> How the four questions turn into a move, on cell S6 of the maze. Estimate the move: q(S6, right) = −1 + 0.9·(0.8·6 + 0.1·3 + 0.1·6) = −1 + 5.13 = 4.13 — here 6 is the value of S7 (two steps to the exit), 3 — the value of S2 (four steps, a slip up takes you there), another 6 — the value of S10 (two steps, a slip down). Get the row: ↑ 1.97 · ↓ 4.13 · ← 1.97 · → 4.13. Pick the move: the maximum 4.13 is at “down” and “right”; on equality we go right by the convention of the course. Walk the episode: from S1 five such steps to S12, the return 3.12. In DQN only the first question changes: instead of the table the estimate is given by the net.

## A frequent mistake

To think that “an agent is a neural net”. An agent is a rule of choice plus memory; the memory can be a table as well as a function. The four questions answer this identically.
