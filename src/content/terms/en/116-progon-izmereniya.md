---
title: "A run"
group: "izmereniya"
order: 120
short: "\"One attempt at a measurement: one random story, no conclusions are drawn from it.\""
confusion: "\"With a “sprint” (one choice) and with “the ladder of games” (a measurement by steps): a run is the whole series of steps.\""
where:
  - title: "Session 5. One run proves nothing"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 4. Why one number is not enough"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
---

## What it is

A run is one attempt at a measurement: one random story in a world. In the bandit it is one played game — a thousand sprints, that is, a thousand choices of an arm (see [Sprint](/about/en/students/mai/rl/terms/78-sprint/)).

## Why one run is not enough

A run is one point, and the world is random. The spread between runs is large, therefore neither the return nor the share of the best is concluded from one run: first a band of independent seeds is collected, and then the median and the corridor are computed (see [Median](/about/en/students/mai/rl/terms/108-mediana/) and [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)). In session 4 the reference is 240 seeds of 1000 sprints.

## The seed and the band

The seed is the number with which the random number generator starts: one and the same seed gives one and the same world and the same numbers, therefore a run can be repeated and taken apart. The band is a set of independent seeds, over each of them its own run is made; from the band the median and the IQR are taken (see [The seed and the seed window](/about/en/students/mai/rl/terms/112-sid-seed-i-okno-sidov/)).

## What the numbers of a run show

A series of 200 episodes in the maze (session 2): the greedy strategy — 1.72, ε-greedy (ε = 0.1) — 1.18. The difference of 0.54 between them is the price of exploration: ε-greedy walks at random every tenth share of steps, and on those steps it earns worse.

## Example

> Five runs of one config on one world, seeds 7–11: the return 1.40 / 1.55 / 1.50 / 1.45 / 1.60. One by one they “prove” anything: 1.60 — “an excellent config”, 1.40 — “so-so”, and both conclusions are true exactly as much as one visit to a coffee place on Friday evening characterises the coffee place. The band: the median 1.50, the corridor [1.45–1.55] — that is a measurement. If a neighbour brought one run with 1.58 and declared “my config is better” — that is the right tail of the same distribution, not a discovery.

## A common mistake

To report the result of one run: this is not “a measurement” but one point that could have been carried away. And the second mistake — to believe that the seed makes the world the same for everyone: the same world comes out with the same world seed, and the agent seed influences how the agent walks over it (see [Knobs: training, strategy, world](/about/en/students/mai/rl/terms/90-ruchki-obuchenie-strategiya-mir/)).
