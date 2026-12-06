---
title: "Sprint"
group: "bandity"
order: 30
short: "The working unit of counting in the bandit: one choice, one reward, one update of the estimate."
confusion: "With a step in the full problem: in the bandit a step does not lead to a new state, the reward arrives at once."
where:
  - title: "Session 3. The bandit: how the step works"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 5. One run proves nothing"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. How it was in a standing world"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

A sprint is the working unit of counting in the bandit: one action, one reward, one update of the estimate. The estimate is our number of how much the arm brings on average.

## Why such a unit is needed

To measure progress on one scale. The return per sprint (see [Return per sprint](/about/en/students/mai/rl/terms/105-dohod-za-sprint/)), the share of the best (see [Share of the best](/about/en/students/mai/rl/terms/106-dolya-luchshego/)) and regret (see [Regret](/about/en/students/mai/rl/terms/107-regret/)) are counted over sprints, and then different strategies are comparable. A step in another problem is a different unit: for example, a game of saper 4 × 4 is at most fourteen moves, not one sprint, so numbers from different problems cannot be compared directly.

## How it looks in our course

In session 5 one run is 1000 sprints per “configuration × world” pair (see [Configuration of a strategy](/about/en/students/mai/rl/terms/91-konfiguraciya-strategii/)), and 30 agent seeds per such pair (a seed is the number that sets the randomness of a run): one run proves nothing, you need a band (see [The horizon of a run](/about/en/students/mai/rl/terms/95-gorizont-progona/)).

## Example

> The reference of session 3: a run is 1000 sprints. Sprint No. 1: you pull A, got 0, the estimate of A is 0. Sprint No. 2: you pull B, got 1, the estimate of B is 1. One sprint = one line “arm → reward → new estimate”. Return per run = sum of rewards / 1000. In saper 4 × 4 that will not work: a game is up to fourteen moves with one reward at the end. That is why the metrics of the course (return per sprint, share of the best, regret) measure sprints: on this scale strategies are comparable, and “the return per game of saper” and “the return per run of the bandit” are numbers from different worlds.

## A common mistake

Confusing a sprint with an episode (see [Episode](/about/en/students/mai/rl/terms/21-epizod/)). An episode is a chain of steps from start to end: in saper 4 × 4 there are at most fourteen moves, in chess a game is dozens of moves. A sprint is exactly one choice and one reward, and in the bandit the whole episode consists of a single sprint: there is no state, no chain. And second: confusing a sprint with a move in chess — there a move is one step inside an episode, not a sprint.
