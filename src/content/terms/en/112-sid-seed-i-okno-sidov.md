---
title: "The seed and the seed window"
group: "izmereniya"
order: 80
short: "The starter value of the random number generator: one and the same seed gives one and the same world and the same numbers."
confusion: "With an “experiment”: the seed fixes the randomness, and the seed window sets how many runs go into the table."
where:
  - title: "Session 6. Cross-check: one world — one number"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Lab 2. The order of work"
    href: "/en/students/mai/rl/labs/02-laboratornaya-2/"
  - title: "Session 3. Reference numbers"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
---

## What it is

The seed is the number with which the random number generator starts. One and the same seed gives one and the same world and the same numbers: the world here is a concrete realisation of the drift of the arm averages (see [The world (a realisation of the drift)](/about/en/students/mai/rl/terms/93-mir-realizaciya-dreyfa/)). The seed window is a set of independent seeds over which the strategy is run; in the report it is written as a range of seeds.

## Why both are needed

The seed provides the reproducibility of one run: it can be repeated and taken apart, where the number came from. The seed window provides the stability of the conclusion: one number proves nothing, a band is needed — a row of independent runs from which the median and the corridor are taken (see [Median](/about/en/students/mai/rl/terms/108-mediana/) and [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)).

## How it looks here

In lab 1: no fewer than 100 independent runs per point, each with its own training seed; the random number generator of the evaluation is separate from the training one, otherwise the evaluation games consume the training sequence and the run with the same seed stops reproducing. In chess: the training seed is 42, the evaluation seed is 1042, for pairs — the pair number.

## Example

> A seed is the key to a random story: a run with seed 7 gives a concrete world and a concrete return, say 1.17; run it once more with seed 7 — the same numbers byte for byte, and one can take apart where they came from. Seed 8 is already another story: 1.34. Every number is “correct”, but each is one point. A seed window of 7–36 (30 seeds) is a band: 30 runs from which the median and the corridor are computed, say 1.20 [1.05–1.38]. The seed answers the question “how to repeat”, the window — “how many times to repeat so as to believe”.

## A common mistake

To set one seed and make conclusions: this is one point, not a band. And the second one: to believe that the same seed on different laptops will give the same result — the generators may differ, and the divergence of trajectories is expected here.
