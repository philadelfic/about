---
title: "The one-armed bandit"
group: "bandity"
order: 20
short: "A bandit with a single arm: there is no choice, all that is left is to estimate the average payoff honestly."
confusion: "With the full problem: since there are no arms, there is nothing to explore — only the estimate of the average is left."
where:
  - title: "Session 3. The bandit: how the step works"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 3. What we did in this session"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
---

## What it is

The one-armed bandit is a problem with one arm: there is no choice at all, all that is left is to honestly count the average payoff (the average reward the arm gives over many pulls). The agent does not decide what to pick — it decides how to update the estimate of that single arm (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)).

## What it is for

As a baseline. Before arguing with the strategies, you have to understand how much “just wait and count” gives at all — otherwise there is nothing to compare with. The difference between the one-armed and the multi-armed bandit is exactly exploration: as soon as there are several arms, the question “which one to pull” appears, and it is on that question that strategies are compared.

## How it looks in our course

The one-armed bandit in life is a slot machine: there is one arm, and all that is left is to estimate its average honestly. The other examples of session 3 — an A/B test, doses of a medicine, recommendations — are already multi-armed: there are several arms, and a choice appears. All these examples are illustrations, not separate terms of the course. The numbers: the three arms of the reference have averages 0.3 / 0.8 / 1.3 (session 4). If you always pull the best arm, the return will be 1.30 — the same as the oracle gives (see [The oracle](/about/en/students/mai/rl/terms/85-orakul/)); if you always pull the weakest one, the return is about 0.3 — roughly what our greedy policy gives (0.31), the one that got stuck on one weak arm and never picked the best. In the course the one-armed bandit is the reference point all strategies are compared against: the greedy policy, ε-greedy, UCB, gradient (see [Kinds of strategies](/about/en/students/mai/rl/terms/88-vidy-strategiy/)).

## Example

> There is one arm — C with an average of 1.3. There is nothing to choose: every sprint you pull it and update the estimate. The first three rewards 1.2 / 1.5 / 1.0 — the estimate by the 1/n rule is (1.2 + 1.5 + 1.0)/3 = 1.23, and that is the agent's only job. The whole difficulty of the course starts when there are three arms (0.3 / 0.8 / 1.3): the question “what to pull” appears. The control point: an infallible “player” with the single arm C gives 1.30 per sprint — like the oracle, because with one arm there is nowhere to make a mistake.

## A common mistake

Thinking that “the one-armed bandit is not about reinforcement learning”. On the contrary: it is the most honest setting, the one where you can see what exactly we measure. And second: relying on the average over the whole history when the payoffs have already changed (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)).
