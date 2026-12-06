---
title: "Median"
group: "izmereniya"
order: 40
short: "The middle of the distribution of results: resistant to long tails, unlike the mean."
confusion: "With the arithmetic mean: the metrics have a long right tail, and the mean drifts to where the typical run does not live."
where:
  - title: "Session 4. The median and the IQR — and how to compute them"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 4. Why one number is not enough"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. One run proves nothing"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The median is the number that splits a set of results in half: half of the runs gave less, half more. It is computed over a sorted list: take the middle, and with an even number — the mean of the two middles.

## Why the median and not the mean

The median is resistant to “tails” — rare very lucky or very bad results. One outlier — a lucky game, a failure, a bug in the code — will barely move the median, while the mean drifts far away because of it. In the course the metrics have a long right tail: ε with α = 0.1 had runs of up to 91 %, and rare lucky runs pull the mean up, to where the typical run does not live.

## How it looks here

Session 4: the entry “53 % [41–67]” reads like this: in a typical run the strategy pulled the current best in 53 % of sprints; a quarter of the runs was below 41 %, a quarter above 67 %, half — inside (see [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)). In lab 1 the median over the runs is a mandatory part of the report, together with the IQR: the tables carry “median [corridor]”, and the mean goes alongside, but not instead of the median.

## Example

> Five runs of ε-greedy on one world gave shares of the best: 40, 44, 53, 62, 91. The median is 53 (the middle of the sorted list). The mean is (40 + 44 + 53 + 62 + 91) / 5 = 290 / 5 = 58: one run with 91 dragged it five points up, to where the typical run does not live. That is exactly the “long right tail” of session 4 — that is why the median goes into the report, and the mean only accompanies it. And a check: the median is computed over a band of runs; computing it “inside one run” is impossible — over one number the median equals the number itself.

## A common mistake

To confuse the median with the mean: these are different numbers, and the course deliberately separates them. And the second one: to take the median over one run — the median is computed over a band of runs (in lab 1 — no fewer than 100); over one run it equals the number itself and says nothing.
