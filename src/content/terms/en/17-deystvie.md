---
title: "Action"
group: "osnovy"
order: 100
short: "\"What the agent can do in this state: a move, a cell number, the choice of a jug.\""
confusion: "\"With a parameter of the strategy: an action is a concrete choice, not a rule of choice.\""
where:
  - title: "Topic 02. Notation S, A, R, t"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 02. The agent cycle and the environment"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
---

## What it is

What the agent can do right now: go up, down, left, right, name a cell, choose a jug. Formally these are the elements of the set **A** — the set of all actions — and at moment t (t is the number of the step) the agent picks one of them, and the chosen action is denoted a_t.

## What it is not

An action is a concrete choice, not a rule of choice. A parameter of the strategy (for example, ε — the share of random probes in [The ε-greedy strategy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)) says with what probability to take this or that action, but ε itself is not an action. And an action is not an estimate: Q(s, a) is the price of a move from state s (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)), not the move itself.

## How it looks here

In the maze 3 × 4 the actions are four: up, down, left, right — in the code these are the numbers `0, 1, 2, 3`. Beyond the border of the grid the agent stays in place: the action took place, the cell did not change, and the step is paid for all the same (−1).

In saper 4 × 4 an action is the number of a closed cell: if eleven cells are closed, there are eleven actions, and towards the end of the game the choice shrinks. In chess there are 4 672 = 64 × 73 actions, but the legal ones in a concrete position are counted separately.

## Example

> In saper 4 × 4 at the start of the game 16 cells are closed — and there are exactly 16 actions: “open the cell with such-and-such number”. The agent opened five cells — eleven actions remain, and it is a different set than at the start of the game. In the maze 3 × 4 the actions are always four (in the code 0, 1, 2, 3), but from cell S4 “right” is a step into the wall: the agent stays in S4, and pays −1. So the number of actions is constant, and the number of useful actions depends on the state — and the mask of legal moves refines it.

## A frequent mistake

To think that the number of actions is constant: it depends on the state. The second — to confuse an action with its legality: a legal move is the one available in the position, see [The mask of legal moves](/about/en/students/mai/rl/terms/18-maska-legalnyh-hodov/).
