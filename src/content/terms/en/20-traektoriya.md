---
title: "Trajectory"
group: "osnovy"
order: 130
short: "\"A recorded sequence: the states, actions and rewards along which the agent went.\""
confusion: "\"With the history of a chess game: in a trajectory the transition “state → action” matters, not the move itself.\""
where:
  - title: "Topic 02. Trajectory, episode, terminal state"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
---

## What it is

A trajectory is the record of one interaction of the agent with the environment: the chain of states, actions and rewards that remains after a run.

$$
s_0 \to a_0 \to r_1 \to s_1 \to a_1 \to r_2 \to s_2 \to \dots
$$

It reads like this: s_0 — the initial state, a_0 — the first action, r_1 — the reward for it, s_1 — the state after that step, and so on to the end. It is the whole history of the interaction — from the initial state to the end.

## What it is for

The return for the episode is computed along the trajectory (see [Return G](/about/en/students/mai/rl/terms/24-dohod-g/)), and separate transitions are cut out of it — the very records on which training goes. The earlier the point on the trajectory, the more future rewards enter its return.

## How it looks here

A run from S1 at seed = 7 (the seed is the number that sets the randomness: the same seed gives the same episode) in the maze: S1 → S2 → S3 → S4 → S8 → S12 — five steps, the return 3.12. The return is computed by the formula with weights: four steps of −1 with the weights 1, 0.9, 0.81 and 0.729 and the exit with +10 under the weight 0.6561 — in total 3.12. The values of the cells of the same route are computed by the same formula — it is the return from the cell to the end of the episode: one step from the exit (S8 and S11) — 10.00, because entering pays +10; further 8.00 (these are S4, S7, S10), 6.20 (these are S3, S6, S9), 4.58 (these are S2 and S5) and 3.12 at S1 in the far corner: the further to the exit, the smaller the value of the cell.

## Example

> The trajectory of a run from S1 at γ = 0.9: S1 →(right) S2 →(right) S3 →(right) S4 →(down) S8 →(down) S12. The rewards with weights: −1·1, −1·0.9, −1·0.81, −1·0.729, +10·0.6561 — the return 3.12. Transitions for training are cut out of this record: for example (S2, “right”, −1, S3) — one row of experience for the Q table. One trajectory — and the whole picture of the episode, and the bricks on which the agent learns.

## A frequent mistake

To confuse a trajectory with the history of a chess game: there the moves themselves are recorded in algebraic notation (letters and digits, for example e2–e4), while here the binding “state → action” matters. Without the state a move is worth nothing — the estimate is computed for the pair “state, action”.
