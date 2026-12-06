---
title: "Reinforcement learning"
group: "osnovy"
order: 10
short: "\"Learn from the consequences: there are no correct answers, there is a reward for what the agent did.\""
confusion: "\"With supervised learning: there they give labelled examples, here — only the consequences of one's own actions.\""
where:
  - title: "Topic 01. The scope of applicability"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
  - title: "Topic 01. The three paradigms of learning"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

Reinforcement learning (RL) is a method in which a system learns to pick actions by the consequences of those actions. The one who makes decisions is called the agent in the course, and the world in which the agent acts is the environment. Nobody gives correct answers: there is only a reward for what the agent did.

From this, three consequences follow that distinguish RL from the other approaches:

* **No labelling.** Instead of a correct answer — a reward signal, often rare and delayed.
* **The agent collects the data itself.** What it sees next depends on what it did now.
* **Responsibility for the decision.** One has to evaluate not a separate move but the whole sequence to the end.

## When RL is really needed

A task fits if the decisions go in sequence, the result is delayed, and one can try things with the environment safely. The full list of signs is on the page [Five signs of an RL task](/about/en/students/mai/rl/terms/12-pyat-priznakov-rl/). There are ready correct answers — that is [Supervised and unsupervised learning](/about/en/students/mai/rl/terms/14-obuchenie-s-uchitelem-i-bez-uchitelya/); structure is needed in data without decisions — unsupervised learning.

## Examples of the tasks of the course

Saper 4 × 4: a field of 4 × 4, two mines, the reward +1 for a win and −1 for a mine — and only at the end of the game. Tic-tac-toe 3 × 3: +1 for a win, 0 in the other cases. Chess: 4 672 possible moves, twenty legal in the starting position. The taxi task: the agent drives passengers across a grid, chooses by itself where to go and whom to pick up, and the reward comes for each delivered ride. In all of them there is an environment, there is a reward and there is no labelling.

## Example

> Saper 4 × 4, two mines, intermediate moves pay 0. The first game: the agent opens cells at random, on the seventh move — a mine, −1, the end. Over the whole game nobody ever told it which move was correct — only −1 at the very end. After 100 000 such games the same agent wins 96.8 % of the games (random play — 0.5 %). Not a single correct answer was shown to it — only the reward for the consequences.

## A frequent mistake

RL is not necessarily a neural net. The basic methods of the course are tabular: the strategy and the value estimates can be kept in a table of states and actions. A net is needed where there are too many states to enumerate them in a table.
