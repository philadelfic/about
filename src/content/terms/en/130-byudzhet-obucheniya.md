---
title: "Training budget"
group: "izmereniya"
order: 135
short: "How many training steps one run gets. For two compared methods the budget must be the same."
confusion: "With the number of runs and the horizon of a run: the budget is the training steps inside one run."
where:
  - title: "Session 11. A fair comparison: five violations"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
  - title: "Lab 3. How much to compute and how to evaluate"
    href: "/en/students/mai/rl/labs/03-park-taksi/"
---

## What it is

The training budget is the number of steps over which one run trains the table. It is not the number
of runs and not the length of an evaluation run: the budget counts only training steps (see
[A run](/about/en/students/mai/rl/terms/116-progon-izmereniya/) and
[Evaluation run](/about/en/students/mai/rl/terms/128-ocenochnyy-progon/)).

## Why it is needed

A method that was given more steps gets an advantage unrelated to the update rule. Therefore different
training budgets without an explicit warning are the first of the five violations of a fair comparison
(see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)).

## Example

> Lab 3: the guideline is 500 000 training steps per run; on a slow machine the volume can be reduced,
> but not below 100 000 steps, with a note in the report. The number of runs (at least 300 per point),
> the evaluation window and its order do not change at that. The comparison “SARSA was trained for
> 500 000 steps, Q-learning — for 100 000” is unfair: the difference of medians is explained by the
> budget, not by the method.

## A common mistake

Counting the number of runs or the length of an evaluation run as the budget. And the second one: to
reduce the budget on a weak machine and not say so in the report — then the points stop being
comparable with each other.
