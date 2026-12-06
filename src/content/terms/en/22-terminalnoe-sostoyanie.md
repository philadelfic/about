---
title: "Terminal state"
group: "osnovy"
order: 150
short: "\"The state in which the interaction stops: there is nothing beyond it and there is no goal in it.\""
confusion: "\"With the state where all the moves are losing: what makes a state terminal is not quality but the rule of the environment.\""
where:
  - title: "Topic 02. Trajectory, episode, terminal state"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 05. The terminal: beyond the exit there is nothing"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

The state in which the interaction stops: there is nothing beyond it — no next state, no next reward. In code it is recognised by the end flag (`done`) — beyond it the environment accepts no actions.

## What it is for

The terminal has no next state, so the target of the last step has a special form: there is nothing beyond the terminal, its value is zero, and only the reward for the entering itself remains in the target. In the maze entering the exit gives +10, and the target of the last step is computed as

$$
\text{target} = r + \gamma \cdot v(\text{terminal}) = 10 + 0.9 \cdot 0 = 10.00
$$

Read term by term: r — the reward for the step of entering (+10), γ — the discount factor (0.9), v(terminal) — the value of the exit, and it is zero: there is nothing beyond it. The result 10.00 is the target towards which training pulls the estimate of the last step.

## How it looks here

The exit S12 is the terminal state of the maze: it has no row in the table of estimates Q(s, a) at all, the table 11 × 4 is counted over the playing cells. In saper the game ends either in a win (+1) or in a mine (−1), and γ = 1 is honest there: there is an end, no discount for the future is needed.

## Example

> The target of the last step of the maze. The agent in S8 picks “down”, the environment returns +10 and done. Target = r + γ·v(terminal) = 10 + 0.9·0 = 10.00: the value of the exit is zero, because there is nothing beyond it. The erroneous variant “and what next?” — to count the entering as an ordinary step and to invent a future after the terminal: it would come out −1 + 0.9·0 = −1.00 instead of 10.00, and the table would learn “it is not worth going to the exit”. In saper it is the same: on a mine the environment gives −1 and done, the update takes only the reward, without the next cell.

## A frequent mistake

To think that the quality of the position makes a state terminal. No: in the maze a cell with bad estimates stays ordinary, and in chess a game ends in mate or a draw for a human, but in our chess environment games are not played out to mate — the environment cuts the episode off. And the second mistake — to ask at the last step “and what next?”: it would come out −1 + 0.9 · 0 = −1.00 instead of 10.00, and the agent would learn that going to the exit is bad.
