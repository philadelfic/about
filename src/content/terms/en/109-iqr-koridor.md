---
title: "IQR (corridor)"
group: "izmereniya"
order: 50
short: "The corridor from the 25th to the 75th percentile: half of all runs live inside it."
confusion: "With the min–max range and with the “corridor of dish averages” in the cafe simulator: here the corridor is the central 50 % of runs, there — the bracket of possible averages."
where:
  - title: "Session 4. The median and the IQR — and how to compute them"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. Corridor: median and quartiles"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 5. Why not the range"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

IQR (the interquartile range) is the width of the corridor: the difference between the 75th and the 25th percentile. A percentile is a value below which such and such a percentage of measurements lies: below the 25th percentile lies a quarter of the runs, below the 75th — three quarters. The corridor is the interval from the 25th to the 75th percentile, inside which half of all runs live; at the sessions it was called the interquartile range, the IQR, and simply “the corridor”.

## Why it is needed

The median says where we are, the corridor — how stable the results are. A wide corridor means that one number is not enough: a conclusion based on it will be unreliable. And the corridor is not symmetric: from [66–68] one cannot infer “67 ± 1” — down and up from the median there can be a different number of points. The symmetric measure of spread is the [Standard deviation](/about/en/students/mai/rl/terms/117-standartnoe-otklonenie/), but in the report it goes alongside the corridor, not instead of it.

## How it looks here

At the tournament the line looks like this: “share of the best 67 % [66–68]” — that is the median and the corridor: a quarter of the runs below 66 %, a quarter above 68 %, half — inside; the width of the corridor is 68 − 66 = 2 points. For greedy on the second world the corridor is [24–38] at a median of 38: 14 points down, 0 up — the median stands exactly on the upper edge, and this is visible at once.

## Example

> Eight runs of one config gave shares of the best: 61, 64, 66, 67, 67, 68, 70, 81. The median is (67 + 67) / 2 = 67. The lower half is 61, 64, 66, 67: its middle is 65 — that is the 25th percentile. The upper half is 67, 68, 70, 81: its middle is 69 — that is the 75th. The corridor is [65–69], the width is 4 points, exactly half of the runs inside (66, 67, 67, 68). The outlier 81 did not get into the corridor and did not stretch it — that is what quartiles are for instead of the range: the range here would be 61–81 and would rest on the two outermost runs.

## A common mistake

To confuse the IQR with the range: the range takes the extreme values and stretches from one outlier, therefore the course rejected it in favour of quartiles. And the second one: to believe that “outside the corridor is an error”: half of the normal results lie outside it.
