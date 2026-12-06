---
title: "Configuration of a strategy"
group: "strategii"
order: 40
short: "A strategy together with the values of its knobs: configurations are compared, not the name of a strategy."
confusion: "With a strategy: a strategy without the values of its knobs is a family, not concrete behaviour."
where:
  - title: "Session 5. A fair comparison"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 5. What the tournament showed"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 5. How the game went"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

A configuration of a strategy is a strategy together with the values of its knobs (the regulators ε, α, c, η; see [The knobs of a strategy](/about/en/students/mai/rl/terms/89-ruchki-strategii/)) and with the estimate update rule (1/n — the average over the whole history, or α — a constant step). “ε = 0.1 and α = 0.3” is one configuration, “ε = 0.1 and α = 0.1” is another. Configurations are compared, not the names of algorithms.

## How it looks in our course

There were 10 configurations in the tournament, and a result line looks like this: “config 6 (UCB c 2 · 1/n) | share of the best 67 % [66–68] | return 1.53 [1.52–1.54] | regret 0.12 [0.12–0.13]”. In parts: UCB c 2 — UCB with the bonus c = 2, 1/n — the estimate is counted as the honest average over the whole history; the share of the best — what share of the sprints the agent pulled the best arm, [66–68] — the corridor, the central 50 % of runs (see [IQR (the corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)); the return — how much was earned per sprint on average (see [Return per sprint](/about/en/students/mai/rl/terms/105-dohod-za-sprint/)); regret — how much fell short against the best arm (see [Regret](/about/en/students/mai/rl/terms/107-regret/)). The run went on world 1, 30 agent seeds of 1000 sprints each.

## Why so

Otherwise the comparison is unfair: “UCB against ε-greedy” is a comparison of two families, not of two points. In the tournament it is visible directly: greedy on world 1 gave 0 %, while UCB with c = 1 and the α rule (config 5) — 75 % [74–78], UCB with c = 2 and the 1/n rule (config 6) — 67 % [66–68]. The difference between configurations inside one algorithm can be larger than the difference between algorithms.

And the reverse: configs 5 and 6 differ in two axes at once — both the value of c and the update rule — so their difference cannot be attributed to one knob (see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)).

## Example

> “UCB” is not a result; there are two results. Session 5, world 1: config 5 (UCB, c = 1, the estimate with step α) — share of the best 75 % [74–78]; config 6 (UCB, c = 2, the estimate 1/n) — 67 % [66–68]. How to read the pairs: (1) in the report we always write the values of the knobs and the update rule — the line “UCB won” is irreproducible, and that is the first claim at the defence; (2) we want to understand the influence of one knob — we take a pair where only it changes, for example UCB c = 1 against UCB c = 2 at the same 1/n; (3) the pairs where two axes change at once (configs 5 and 6: both c and the rule) we read as “configuration against configuration” — a difference of 8 points cannot be hung either on c or on the rule separately.

## A common mistake

Attributing the win to the algorithm: first you have to check that what wins is exactly the change of the knobs, not a change of the world or of the number of seeds. And second: not writing the values of the knobs in the report — then the result is irreproducible, and that is the main claim at the defence.
