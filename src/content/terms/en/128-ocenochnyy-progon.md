---
title: "Evaluation run"
group: "izmereniya"
order: 125
short: "A run without training and without randomness: greedily (ε = 0) in a separate environment — this is how a learned policy is measured."
confusion: "With a training run: in an evaluation one no training happens, and random steps do not enter it."
where:
  - title: "Session 11. The evaluation protocol"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
  - title: "Lab 3. How much to compute and how to evaluate"
    href: "/en/students/mai/rl/labs/03-park-taksi/"
---

## What it is

An evaluation run is a run of the learned table without training and without exploration: the agent
acts greedily (ε = 0, see [ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/))
in a separate environment with a separate generator. Training does not go on in the evaluation
environment; the average income over the last 2000 steps goes into the report and the log.

Three conditions are needed for different reasons:

- **greedily** — we measure the learned policy, not random steps;
- **a separate environment and a separate generator** — the evaluation changes nothing in what it
  evaluates;
- **one seed rule and one length** — the procedure is one for all points and baselines, therefore the
  numbers are comparable.

## Why it is needed

Training and evaluation answer different questions. Training changes the table; evaluation answers
the question of which table is better when the agent has stopped exploring. Separating them, we do
not mix the learned behaviour with exploration (see [A run](/about/en/students/mai/rl/terms/116-progon-izmereniya/)
and [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## Example

> Lab 3: an evaluation run — 20 000 steps of the greedy policy in a separate environment; the average
> income over the last 2000 steps goes into the report. The seed of the evaluation environment is
> obtained from the seed of the run by one rule for all points. The share of served demand and the
> share of steps with an executed repositioning are also counted from the log of evaluation runs.

## A common mistake

To count a metric on training runs, where part of the steps are random. Then it is not the learned
policy that is measured but a mixture of the policy and exploration, and for the two methods the
conditions turn out to be different. If the metric is nevertheless counted on training runs, this is
stated in the report — the rule must be one for all points.
