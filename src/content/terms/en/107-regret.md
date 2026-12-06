---
title: "Regret"
group: "izmereniya"
order: 30
short: "The average reward we fell short of the current best by: the smaller, the better."
confusion: "With return: regret measures the miss against the best arm, return — how much was brought in; a loss and a shortfall are different numbers."
where:
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. Three metrics of one run"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Lab 2. The statement"
    href: "/en/students/mai/rl/labs/02-laboratornaya-2/"
---

## What it is

Regret — by how much on average per one sprint we fell short compared with the one who at that moment always takes the best arm. Regret is counted by the true averages of the arms, not by the rewards: the environment knows the best arm, the agent does not.

## Why it is needed

Regret answers a strict question: how far the strategy lagged behind the oracle — the strategy that always takes the best arm (see [Oracle](/about/en/students/mai/rl/terms/85-orakul/)). By return in a moving world one can look good and simply be lucky, while regret shows the quality of the choice: the lower it is, the more rarely and the more cheaply the strategy made mistakes. Therefore regret and return ([Return per sprint](/about/en/students/mai/rl/terms/105-dohod-za-sprint/)) diverge — these are two different questions about one agent.

## How it looks here

Session 4: greedy — 0.62; ε with 1/n — 0.24; ε with α = 0.3 — 0.10; UCB with α = 0.1 — 0.08; gradient — 0.22. The estimate update rules in this table: 1/n — the estimate as an honest average over the whole history, α — a constant step (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)). By return these strategies stand side by side, while regret distinguishes them more subtly: UCB misses more often, but more cheaply — it takes the second arm, not the worst one.

## Example

> One sprint: the true averages now are A — 1.3, B — 0.8. The agent took B and received a reward of 0.5 (the reward is noisy). The regret of this sprint is not 1.3 − 0.5 = 0.8 (that is a comparison with the reward), but 1.3 − 0.8 = 0.5: half a reward fell short on average. Over a run of 1000 sprints: ε with α = 0.3 has a regret of 0.10 — about 100 in unearned reward in total; greedy 0.62 — about 620. From here it is also visible why regret and return diverge: one can earn decently on the second arm and still fall short of the ideal every sprint.

## A common mistake

To confuse regret with “a bad return”: these are different things, in a moving world they diverge. And the second one: to count regret relative to the best arm frozen at the beginning — then we compare with what was better once, not with what is better now.
