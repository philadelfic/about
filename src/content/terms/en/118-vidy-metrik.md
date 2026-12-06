---
title: "Types of metrics"
group: "izmereniya"
order: 140
short: "\"A map of metrics: return, share of the best, regret, median and IQR, win rate — and what to compare with what.\""
confusion: "\"With the metrics of training quality (|Q − q*|, correct greedy actions, the size of the table): they judge how the table is learned, not how the strategy behaves in the world.\""
where:
  - title: "Session 5. Three metrics of one run"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 4. How to compare two strategies"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Lab 1. Requirements on the numbers"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
---

## What it is

A metric is a measured quantity by which an agent or a strategy is judged. Metrics answer different questions, and one digit proves nothing. Here are all of them, with which we measure:

| Metric | What it measures | How to read |
|---|---|---|
| Return per sprint | how much on average one choice brings | more — better |
| Share of the best | how often the best arm was taken | more — better, but in a moving world “the best” changes |
| Regret | how much fell short against the best option | less — better |
| Median and IQR | the typical result and the spread | not a separate metric but the form of a record of any of them: “67 % [66–68]” |
| Win rate | the share of wins on a fixed protocol | more — better |
| The size of the table | how many pairs “state, action” are learned | this is the volume of memory, not the quality |
| Estimation error \|Q − q*\| | how far the estimates are from the true ones | less — better |
| Correct greedy actions | how many times the greedy choice coincided with the optimal one | more — better |

The first five rows are about the behaviour of the strategy in the world, the last three — about the quality of training, that is, about how well the table is learned. In the row “Estimation error” Q is our learned estimate, q* is the true value under the optimal policy (the star in the course means “optimal”, see [Types of estimates: V, Q and the optimum](/about/en/students/mai/rl/terms/73-vidy-ocenok/)). “Correct greedy actions” are counted by the cells of the maze: in how many of them the greedy move coincided with the optimal one — for example, 10 out of 11 for Monte Carlo.

## What to compare with what

Each metric has its own truth. In session 4 this was taken apart on two metrics at once: by the share of the current best UCB and ε with α = 0.3 are almost equal, and by regret UCB misses more often, but more cheaply — it takes the second arm, not the worst one. Therefore strategies are compared by two numbers at once: return says “how much was received”, the share of the best — “did we choose correctly”. One without the other lies.

At the tournament of session 5 one configuration gives three numbers at once: “share of the best 67 % [66–68] | return 1.53 [1.52–1.54] | regret 0.12 [0.12–0.13]” — and they must be read together, not one by one.

## Example

> Config 6 on world 1 gives three numbers at once: share of the best 67 % [66–68], return 1.53 [1.52–1.54], regret 0.12 [0.12–0.13]. We read them as answers to three questions: “it earns 1.53 per sprint”, “in 67 sprints out of 100 it took the truly best arm”, “every sprint it fell short of the ideal by 0.12 on average”. Reporting with one number is impossible: a config with the same return but a regret of 0.30 earns “just the same” and at that guesses instead of choosing. The first five rows of the table are about the behaviour in the world, the last three (the error |Q − q*|, correct greedy actions, the size of the table) — about how the table is learned; these are different questions, and their reports must not be confused.

## A common mistake

To report with one metric where two were required: in lab 1 the share of wins, the median and the IQR over 100 runs per point are mandatory. And the second mistake — to believe that “the size of the table is bigger” means “the agent is smarter”: the table grows from the visited states, not from the quality of the estimates.
