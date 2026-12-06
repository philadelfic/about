---
title: "Monte-Carlo"
group: "ocenivanie"
order: 230
short: "“The method that waits for the end of the episode and moves the estimate towards the full return for the rest of it.”"
confusion: "“With the ‘Monte-Carlo method in general’: here it is a specific way of estimating in RL, not about random sampling.”"
where:
  - title: "Topic 05. Monte-Carlo: wait until the end of the episode"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. What Monte-Carlo cannot do"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

The Monte-Carlo method — training over experience in which the update target (see
[The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)) is taken not from a
single step but in full: we wait for the end of the episode, compute the return G over the whole
game (the return — all the rewards until the end with the discount γ applied, see
[Return G](/about/en/students/mai/rl/terms/24-dohod-g/)) and move the estimate of every
“state, action” pair that occurred in the episode towards it.

## Pros and cons

Why it is needed at all: in short episodes it is the most honest method — the target equals the
true return, and TD is compared against it in the course on the same numbers.

The target is a true fact: it is not biased (see
[Bias and variance](/about/en/students/mai/rl/terms/62-smeschenie-i-razbros/)), because there is
no model of the environment in it. But a whole game is needed, and in a continuing task (see
[Episodic and continuing tasks](/about/en/students/mai/rl/terms/39-epizodicheskaya-i-nepreryvnaya-zadacha/))
there will never be one. Plus the circle: while the game has not ended, there is nothing to
update.

## How it looks in our course

In the 3 × 4 maze Monte-Carlo after a thousand episodes gives an error of 0.89 — the deviation of
the estimate table from the correct answer (on the first episode the error is still 2.54). The
variance is visible in the return itself: with the same greedy policy, over two thousand runs the
mean return is 0.64, the worst −6.29, and 642 of the 2000 runs (about 32 %) went below −0.36. In
chess a game is dozens of moves — waiting for every one of them is expensive, so there it is TD.
In short episodic tasks (the maze, tic-tac-toe) Monte-Carlo works perfectly.

## Example

> Tic-tac-toe (lab 1). A game: X won in 7 half-moves (4 moves by X). The Monte-Carlo targets: each
> of the four X positions in this game gets the target +1 (γ = 1, the return over the game). In
> the next game X lost — the same four positions got −1. The estimate of a position is the mean
> over all the games where it occurred, and it is corrected only after the game. TD on the same
> material would learn after every half-move: the target — the already recorded estimate of the
> next position.

## Common mistake

Mixing the Monte-Carlo method of the course up with “the Monte-Carlo method” in general: here it
is a specific way of estimating in reinforcement learning, not about random sampling. And second:
thinking that waiting for the end is always bad: in short episodes it is exactly the most honest
method.
