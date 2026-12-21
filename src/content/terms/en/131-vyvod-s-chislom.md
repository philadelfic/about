---
title: "Conclusion with a number"
group: "izmereniya"
order: 145
short: "A conclusion is a number together with the conditions; the same phrase without numbers remains a hypothesis."
confusion: "With a hypothesis: a hypothesis is tested with a number, while a conclusion is formulated together with the conditions of the experiment."
where:
  - title: "Session 11. A hypothesis or a conclusion"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
  - title: "Session 11. Caution of SARSA — a hypothesis, not a law"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
---

## What it is

A conclusion with a number is a formulation of a result that contains a measured number and the
conditions under which it was obtained: scene, ε, phase, number of runs. A phrase without numbers is a
hypothesis; a number without conditions is not a conclusion either, because it cannot be related to
another number.

## Why it is needed

A conclusion is true in a concrete environment and under the listed conditions. In another task it
may be otherwise, therefore a conclusion always names where and at which settings it was obtained.
Numbers are taken from one's own runs and counted by one protocol (see
[Evaluation run](/about/en/students/mai/rl/terms/128-ocenochnyy-progon/) and
[Median](/about/en/students/mai/rl/terms/108-mediana/)).

## Example

> The form of a conclusion from lab 3, with blanks: “In the [ordinary or penalty] scene at ε = […] the
> share of steps with an executed repositioning in [phase] for SARSA is — […], for Q-learning — […];
> runs — […]; medians of income — […] and […]”. At least three conclusions, each with a number from
> its own runs.

## A common mistake

To write “SARSA is more cautious than Q-learning” and consider it a conclusion. Without a number it is
a hypothesis (see [Caution of SARSA](/about/en/students/mai/rl/terms/127-ostorozhnost-sarsa/)); without
conditions a number cannot be compared with another number.
