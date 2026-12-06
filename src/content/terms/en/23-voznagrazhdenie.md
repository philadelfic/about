---
title: "Reward"
group: "osnovy"
order: 160
short: "\"A numeric estimate of the result of a step: the signal by which one sees that things got better or worse.\""
confusion: "\"With value: the reward is for a step, the value is for a state counting all the future rewards.\""
where:
  - title: "Topic 02. Reward — a signal, not a goal"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Session 7. The reward lives at the end"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

For a step the environment (the world in which the agent acts) gives out one number — how well the step went. Reward and remuneration are one and the same; in the course they more often say “reward”. It is denoted r, and it arrives on the transition, so the index of the reward is one more than that of the action: the action has t, the reward t + 1.

## What it is for

The reward is a signal, not a goal. It answers the question “what did I get now”, and what the agent actually maximises is the total reward over all time: it is called the return (see [Return G](/about/en/students/mai/rl/terms/24-dohod-g/)). To take a pawn now or to make the move that leads to mate in ten moves — of these two bets the first wins the step and loses the game.

## How it looks here

In the maze 3 × 4: a step costs −1, entering the exit gives +10. In saper 4 × 4: +1 for a win, −1 for a mine, 0 for an ordinary cell — the intermediate moves do not pay, everything is decided at the end. In tic-tac-toe 3 × 3: +1 for a win, 0 for a draw, 0 for a loss and 0 for the intermediate moves — a loss is seen as the terminal zero, because the +1 goes to the opponent, not to you.

## Example

> Saper 4 × 4: moves one to thirteen pay 0, the move number fourteen opens a mine — −1 and the end of the game. The reward evaluates the step, but the step is not the only thing at fault: the mine was opened by the action “open cell 7”, and everything before it led to that — all the previous wandering that narrowed the choice. So what is maximised is not the reward of the step but the return for the episode: to take a pawn now — plus to the step and minus to the game. A good self-check: “this move got −1” does not mean “this move was bad” — the signal refers to the consequence, not to the intent.

## A frequent mistake

To confuse the reward with the value of a state: the reward is for a step, the value is for a state counting all the future rewards (see [The value of a state V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)). And the second mistake — to expect the reward to come for the action: it comes for its consequence, so in the code its index is t+1, not t.
