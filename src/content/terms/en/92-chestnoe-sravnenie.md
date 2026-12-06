---
title: "A fair comparison"
group: "strategii"
order: 50
short: "We change exactly one thing — the configuration — and keep the world, the seeds and the number of sprints the same."
confusion: "With a “fair outcome”: the fairness of a comparison does not promise a just result — the world could play into the hands of one configuration."
where:
  - title: "Session 5. A fair comparison"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. Cross-check: one world — one number"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 5. What the tournament showed"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

A fair comparison is the rule by which strategies are compared: we change exactly one thing — the configuration (see [Configuration of a strategy](/about/en/students/mai/rl/terms/91-konfiguraciya-strategii/)) — and keep the world (see [The world (a realisation of the drift)](/about/en/students/mai/rl/terms/93-mir-realizaciya-dreyfa/)), the seeds (see [Seed and the window of seeds](/about/en/students/mai/rl/terms/112-sid-seed-i-okno-sidov/)) and the number of sprints the same.

## How it looks in our course

The world of the tournament: 5 levers (options of choice, like the arms of a bandit) with starting averages 0.3 / 0.7 / 1.1 / 1.5 / 1.9, σ = 0.05 (how much the average of a lever wanders per day), bounds 0.1–1.9, 1000 sprints, 30 agent seeds per “configuration × world” pair, reward noise 0.3 (the agent sees the reward with noise, not the true average), world seed 777 + world number. There are three worlds in the script — three realisations of the same drift, and on each of them all configurations play in one and the same world.

## What it is needed for

Otherwise we compare not strategies but luck: a different world, different seeds, a different number of steps — and any difference in the return is explained by that, not by the quality of the strategy.

The caveat that was said separately at the session: the fairness of a comparison does not promise a fair outcome. It is about one world — in it everybody was on equal terms, but the world itself could play into the hands of one configuration. In the tournament that is exactly what happened: on world 1 the champion was config 5 (75 % [74–78]), on world 2 — config 6 (71 % [70–73]), and both victories are honest: the champion changes from world to world. So the conclusion is drawn from the median with a corridor (see [The median](/about/en/students/mai/rl/terms/108-mediana/), [IQR (the corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)), not from one run.

## Example

> The same config 5 (UCB, c = 1, step α), the same script: world 1 — 75 % [74–78], world 2 — 66 % [61–69]. Nine points of difference — and not a single change of strategy: that is the pure contribution of the world. Hence the four steps of a fair comparison: (1) the world and the seeds are hard-wired into the script and do not change between the compared configs; (2) all configurations run one and the same world; (3) configurations are compared with one another inside one world and one set of seeds; (4) the champions of different worlds are not ranked — on world 1 config 5 won, on world 2 config 6, and both victories are honest, because in each world the conditions were equal. If you want to compare “across worlds” — take the median and the corridor over many worlds, not the first two places from the table.

## A common mistake

Comparing by one run: one run proves nothing, you need a band of dozens of seeds. And second — forgetting to fix the world seed: with another world the leader can change, and the conclusion will stay while the numbers will not.
