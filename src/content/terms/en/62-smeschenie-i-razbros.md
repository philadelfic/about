---
title: "Bias and variance"
group: "ocenivanie"
order: 240
short: "“A trade-off of targets: Monte-Carlo has the more honest target, TD — the steadier one. You pay with one or the other.”"
confusion: "“With ‘environment noise’: variance is about the spread of targets, not about the randomness of transitions.”"
where:
  - title: "Topic 05. Bias and variance: what we pay with"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. The numbers of Monte-Carlo and TD on the maze"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Bias and variance — two properties of the update target (see
[The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)), and you have to choose
between them:

- **bias** — a systematic miss: how far the estimate deviates from the true value on average;
- **variance** — the spread of random deviations of the estimate around that mean.

**Monte-Carlo** has no bias: the target is taken from facts, it is the true return for the rest of
the episode. But the variance is large — one episode gives one measurement, and it wanders from
game to game. **TD** is the opposite: the target is biased (it leans on current, still imprecise
estimates), but the variance is small — one random quantity, the reward for the step, enters the
target.

## What influences it

The learning step α (see [α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)):
it decides how strongly the noise of the target is smoothed. At α = 1 the estimate is exactly the
last measurement, at α = 0.1 — a moving average over roughly the last ten episodes: a measurement
k episodes old enters with the weight α(1 − α)^k, so the “mean” is uneven — the fresh one pulls
stronger. A small α reduces the variance, but the bias of the target does not go away: the TD
target is always assembled from its own estimates, so only the variance is “treated”.

## How it looks in our course

On the simple 3 × 4 maze the methods barely differ, and that is an honest conclusion of the
course: after a thousand episodes the error is 0.89 for Monte-Carlo, 0.94 for Q-learning, 1.30 for
SARSA, and the error threshold of 2.00 is passed by Monte-Carlo on episode 53, by Q-learning on
132. That is, the statement “Monte-Carlo is slower and noisier” is not confirmed by these numbers.
The difference shows where the episodes are long and there are dangerous places: with the same
greedy policy over two thousand runs the mean return is 0.64, and the worst is −6.29.

## Example

> The 3 × 4 maze, all estimates still zero, the truth for S6 — 4.58. The TD target for a step from
> S6: −1 + 0.9 · 0 = −1.00 — the same in every game (no variance), but systematically lying by 5.58
> (bias present). Monte-Carlo waits for the end of the game and takes the fact: in a game without
> slips the target is 4.58 — no bias, but the measurement wanders from game to game (with the
> course’s greedy policy the spread of the return: mean 0.64, worst run −6.29, and 642 of the 2000
> runs — below −0.36). You cannot choose “a method with neither of them”: you pay either with bias
> or with variance.

## Common mistake

Mixing variance up with environment noise (see
[Deterministic and stochastic environments](/about/en/students/mai/rl/terms/37-determinirovannaya-i-stohasticheskaya-sreda/)):
variance is about the spread of training targets, while environment noise is about the spread of
outcomes in the task itself. And second: looking for a method without bias and without variance —
there is none; the question is only the price.
