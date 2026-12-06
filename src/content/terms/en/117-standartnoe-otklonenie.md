---
title: "Standard deviation"
group: "izmereniya"
order: 130
short: "\"A symmetric measure of spread: it goes into the report alongside the median, but not instead of it.\""
confusion: "\"With the IQR: the IQR is about quantiles and is not symmetric, σ is about the distance from the mean and is symmetric.\""
where:
  - title: "Session 4. The median and the IQR — and how to compute them"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 4. About σ = 0.05 and the 68–95–99.7 rule"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
---

## What it is

The standard deviation σ is a symmetric measure of spread: how far the numbers fly apart from the mean. The mean here is the ordinary arithmetic mean of all observations. The meaning is simple: this is the typical distance from the mean to a result. It is computed over runs: σ = √( Σ(xᵢ − x̄)² / (n − 1) ). The division by n − 1, and not by n, is a correction for the fact that the mean x̄ is computed from the same numbers. A caveat for the report: statistics.stdev in Python divides by n − 1, and numpy.std by default — by n (ddof=0), therefore the two ways give different numbers; choose one and compute the whole work with it.

## How it differs from the median and the IQR

- **The median** — the middle of the sample, resistant to outliers (see [Median](/about/en/students/mai/rl/terms/108-mediana/)).
- **The IQR** — the width of the central half (between the 25th and the 75th percentiles); the corridor itself is not symmetric, therefore “median ± half the width” does not come out of it (see [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)).
- **σ** — the distance from the mean, always symmetric: about the same amount of data lies within ±σ.

## Why it is in the report

At session 4 one is required to give for each metric the median and the IQR, and alongside — the mean and the standard deviation: the median shows the typical result, σ — how stable it is. Lab 2 has its own requirement: each table — the median and the IQR corridor over 100 seeds, not one run. But replacing the IQR with σ is impossible: the IQR does not fall apart from one outlier, and σ does.

## The trap of the course

The 68–95–99.7 rule is not applicable to the IQR: it is about σ, and the IQR is about quantiles. They must not be mixed (see [The 68–95–99.7 rule](/about/en/students/mai/rl/terms/114-pravilo-689599-7/)).

## The numbers of the session

At σ = 0.05: 68 % of steps inside ±0.05, 95 % — inside ±0.1. In session 4 this is the σ of the step by which the averages of the arms “crawl”, not the spread of results between runs.

## Example

> Five runs, shares of the best: 60, 62, 64, 66, 68. The mean x̄ = 64. The deviations: −4, −2, 0, 2, 4; the squares: 16, 4, 0, 4, 16; the sum 40. σ with division by n − 1: √(40/4) = √10 ≈ 3.16. The same set with division by n: √(40/5) = √8 ≈ 2.83. Both calculations are “correct” — but the numbers are different, therefore the report is written in one way and it is not changed between the tables. The meaning stays the same: a typical run stands about 3 points from the mean — which means a difference of medians of one point on such a band will be noise, as the rule of corridors says.

## A common mistake

To believe that the spread by σ and by the IQR is one and the same thing. In session 4 the IQR spread of the 1/n rule was 26 points against 14 for the rule with α = 0.1: the rule that remembers the past spreads the results more.
