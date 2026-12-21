---
title: "Baseline policy (baseline)"
group: "strategii"
order: 55
short: "A policy without training, against which trained points are compared: “always wait” and a random one."
confusion: "With a trained point: a baseline does not learn, it is only run under the same evaluation protocol."
where:
  - title: "Session 11. The experiment matrix: eight points and four baselines"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
  - title: "Lab 3. How much to compute and how to evaluate"
    href: "/en/students/mai/rl/labs/03-park-taksi/"
---

## What it is

A baseline policy (baseline) is a policy that does not learn and serves as a comparison point for
trained points. A baseline is run under the same evaluation protocol as trained points (see
[Evaluation run](/about/en/students/mai/rl/terms/128-ocenochnyy-progon/)), therefore its number is
comparable with them.

## Why it is needed

The income of a trained agent says nothing by itself: without a baseline it is unknown how much
training helped. Baselines answer two questions: what the “do nothing” policy gives and what random
choice gives. Comparison with a baseline is part of a fair comparison (see
[A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)).

## Example

> Lab 3: the baselines `wait` (always wait) and `random` (a random action) — in the ordinary scene,
> `wait_penalty` and `random_penalty` — in the penalty one. There are eight trained points and four
> baselines. The baselines of the penalty city are counted in that same penalty scene: policies of
> the ordinary scene are not compared with points of the penalty city — this is the item “different
> environments” from the list of unfair comparisons.

## A common mistake

Comparing a trained point with a baseline from another scene or under another protocol. Then the
difference of numbers is explained by the environment or the evaluation window, not by training.
