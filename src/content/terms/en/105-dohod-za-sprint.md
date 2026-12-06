---
title: "Return per sprint"
group: "izmereniya"
order: 10
short: "The average reward for one choice: the main number by which strategies are compared."
confusion: "With the share of the best: return shows how much was earned, the share — whether the best arm was guessed; one without the other lies."
where:
  - title: "Session 3. Reference numbers"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 5. Three metrics of one run"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. What the program prints"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

Return per sprint — the average reward per one step of the agent: the sum of rewards divided by the number of steps made. In the bandit such a step is called a sprint: the agent chose one arm and received a reward for it (see [Sprint](/about/en/students/mai/rl/terms/78-sprint/)).

## Why it is the main one

Strategies are compared by return: whoever has a bigger average reward per step has earned more on average. But return does not answer the question “did we choose correctly” — another metric answers that, [[link|Share of the best]]. Therefore in the course strategies are compared by two numbers at once.

## How it looks here

At the tournament of session 5 the output line looks like this: “config 6 (UCB c 2 · 1/n) | share of the best 67 % [66–68] | return 1.53 [1.52–1.54] | regret 0.12 [0.12–0.13]”. The number 1.53 is the median of the return, in the brackets there is the corridor: the central half of the runs fit into 1.52–1.54 (see [Median](/about/en/students/mai/rl/terms/108-mediana/) and [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)). The dot in “1.53” is the output format of the script; in the Russian text the same number is written with a comma. In the bandit part of session 3, in the standing world: the greedy strategy — 0.31, the oracle (the strategy that always takes the best arm) — 1.30.

## Example

> Over a run of 1000 sprints config 6 scored a return of 1.53 per sprint. The total reward for the run is 1.53 × 1000 = 1530. A neighbour ran the same config on the same world with another agent seed and got a return of 1.51 — 1510 in total. The difference of 20 in reward over 1000 steps is the noise of exploration, not “the config got worse”: one must judge by the median with the corridor (1.53 [1.52–1.54]), not by single runs. And an eye check: the return per sprint always lies between the worst and the best arm of the world — a number outside this range means an error in the calculation, not a strong strategy.

## A common mistake

To confuse the return per sprint and the return per episode: these are different quantities, normalised by different things. And the second one — to compare by return strategies that were run on different worlds: the world must be one and the same, otherwise the comparison is meaningless (see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)).
