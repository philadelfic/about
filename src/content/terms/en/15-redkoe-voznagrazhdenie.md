---
title: "Rare reward"
group: "osnovy"
order: 50
short: "\"The signal comes rarely: between the action and the estimate a hundred steps can pass.\""
confusion: "\"With the delayed reward: here the signal is not just late but too rare to learn from.\""
where:
  - title: "Topic 01. The price of RL"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
  - title: "Topic 01. When RL is really needed"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

The reward comes so rarely that many steps pass between a move and the signal, and all the rest of the time the reward equals zero. Until the signal arrives there is almost nothing to learn from.

## Why it is expensive

The agent collects the data itself, so the labelling cannot be corrected by hand — one can only change the task. From this, three tricks: to make the signal denser with intermediate rewards, to simplify the task or to start with a simpler version of the environment.

## How it looks here

In saper 4 × 4 the intermediate moves give 0, and everything is decided at the end: +1 for a win, −1 for a mine. The game is short — no more than fourteen moves — but the signal appears only at the very end, and this is seen in the ladder of games — in the share of wins after a different number of training games: 10 games give 1.2 % of wins, 100 — 1.5 %, a thousand — 16.4 %, ten thousand — 68.6 %, a hundred thousand — 96.8 %.

## Example

> Saper 4 × 4: a game — no more than fourteen moves, and thirteen of them pay 0. The whole signal — once at the end: +1 or −1. That is why after the first ten games the agent wins in only 1.2 % of cases: it has not yet accumulated a single connection “move → outcome”. The exam session works the same way: four months of days with zero reward, then the assessment at the exam. The three tricks from the term: make the signal denser (in the maze every step costs −1 — the signal appeared at every step), simplify the task or start with a shortened version of the environment.

## A frequent mistake

To confuse a rare reward with a delayed one: here the signal is not just late but too rare to learn from. And second: to think that the discount γ — the discount factor — will fix it. γ is the factor of [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/), it only devalues future rewards and adds no signal.
