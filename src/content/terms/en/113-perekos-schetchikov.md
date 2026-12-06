---
title: "Counter skew"
group: "izmereniya"
order: 90
short: "How many times the most frequent arm is chosen more often than the rarest one: it is visible who explored and who got stuck."
confusion: "With the share of the best: the skew shows the frequencies, the share of the best — the hits into the current best arm."
where:
  - title: "Session 4. Three strategies in a moving world: the numbers"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 6. Why the Drawn One gives up in the drift"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

Counter skew — how many times the most frequent arm was chosen more often than the rarest one. The counter here is the counter of choices: how many times each arm was taken. In the table of session 4 it is written as “Skew n (max/min)”: 1000 means the most popular arm was chosen a thousand times more often than the rarest one.

## Why it is needed

By the skew it is visible that the strategy almost did not explore the world: if one arm was chosen 1000 times more often than another, the agent did not try it and knows nothing about it. The return and the share of the best may look good meanwhile. In a moving world such a strategy loses: the world leaves, and the agent keeps holding on to its arm (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)).

## How it looks here

Session 4: greedy — skew 1000, ε with 1/n — 20, ε with α = 0.1 — 9, UCB with 1/n — 11, UCB with α = 0.1 — 5, gradient — 21, the oracle — 9. The estimate update rules in this table: 1/n — the estimate as an honest average over the whole history, α — a constant step (see [The estimate update rule](/about/en/students/mai/rl/terms/79-pravilo-obnovleniya-ocenki/)).

## Example

> Three arms, 1000 sprints. The counters of the greedy strategy: A — 990, B — 9, C — 1. The skew is 990 / 1 = 990. While A is the best, the return and the share of the best look excellent, but what does the agent know about C? One measurement — and an old one at that: the world has shifted dozens of times since. The drift changed the leader — the agent will stay holding A, because about the others it has frozen estimates. For strategies with exploration the counters are comparable: in session 4 their skew is 5–21, for the oracle — 9. A skew of 1000 is not “a confident strategy”, it is “a strategy blind to two arms out of three”.

## A common mistake

To believe that “the smaller the skew — the better”. A skew of 9 for ε with α = 0.1 and 5 for UCB is a balance; a skew of 1000 for greedy is sticking to one arm. And the second one: to confuse the skew with the share of the best: the skew is about the distribution of choices, the share of the best — about their quality (see [[link|Share of the best]]).
