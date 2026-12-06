---
title: "Batch"
group: "glubokoe"
order: 80
short: "\"Several transitions over which one step of training is computed at once: ours is 64.\""
confusion: "\"With the experience buffer: the buffer is the warehouse of transitions, the batch is what we take off the shelf in one step.\""
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

A batch is several transitions (see [Experience (a transition)](/about/en/students/mai/rl/terms/55-opyt-perehod/)) over which one step of training is computed at once: the net looks at them together and shifts its weights once. Our batch is 64 transitions.

## Why a batch is needed

One transition gives too noisy a step: the estimate (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)) jumps from the randomness of one outcome. Averaging over 64 transitions makes the step stable: the random swings of a separate outcome are damped in the average about √64 = 8 times. The price — the net has to be updated rarer than steps are made in the environment.

## How it looks in our course

A batch of 64 transitions, Adam with step 10⁻⁴ (see [The optimiser (Adam)](/about/en/students/mai/rl/terms/102-optimizator-adam/)). The transitions are taken from the experience buffer (the last 100 000 steps, see [The experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/)), not from the current game: so the batch can hold transitions from different games, picked at random. While the buffer is not full, there are no batches at all — the first 1 000 steps the agent only plays (see [Warmup](/about/en/students/mai/rl/terms/101-razogrev-warmup/)).

## Example

> The first batch of the course happens at step 1 001, right after the warmup: from the buffer, where a little over a thousand transitions lie, 64 are picked at random — and over them the net makes exactly one step of training. Then more: in one batch transitions from different games easily meet — one from a game played a minute ago, the next — from a game an hour ago. Why average: suppose one loud transition got into the batch — “put the queen under attack — lost, −1”. Alone it would have jerked the estimate of this move by the whole step; among 64 transitions its contribution is one sixty-fourth, and the random swings of a separate outcome are damped √64 = 8 times. So a batch is “a step on 64 voices”, not “a step on one shout”.

## A common mistake

Confusing the batch with the experience buffer: the buffer keeps 100 000 transitions, the batch is 64 of them picked for one step of training. And second: taking the batch only from the current game — then the transitions will be much alike, and the net will learn one path instead of the game.
