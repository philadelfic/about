---
title: "The multi-armed bandit"
group: "bandity"
order: 10
short: "A setting with no model of the world and no states: one arm per step, the reward at once, the payoffs unknown."
confusion: "With the full reinforcement learning problem: the bandit has neither a transition to the next state nor a horizon."
where:
  - title: "Session 3. The bandit: how the step works"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 3. What we did in this session"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Lab 2. The statement"
    href: "/en/students/mai/rl/labs/02-laboratornaya-2/"
---

## What it is

The multi-armed bandit is a problem where you have to choose one of several options and immediately receive a reward. Each option is called an “arm” in the course (like the lever of a slot machine). The average of each arm is unknown in advance, the arms differ from one another, and the average can change over time. There is no state here: the choice changes nothing in the problem itself, so there is no need to plan a chain of decisions.

This is the first step of the course. On it you learn to count the return per step, to measure exploration (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)) and to understand what the shortfall costs (see [Regret](/about/en/students/mai/rl/terms/107-regret/)). All the strategies further on — the greedy policy, ε-greedy, optimistic, UCB, gradient — are ways of picking an arm in exactly this problem (see [Kinds of strategies](/about/en/students/mai/rl/terms/88-vidy-strategiy/)).

## How a step works

You picked an arm → received a reward → updated the estimate of that arm. The estimate is our number of how much the arm brings on average; in the code it is q. One such step is called a sprint (see [Sprint](/about/en/students/mai/rl/terms/78-sprint/)). The steps follow one another: picked, received, updated — and that is it, there is no plan for the future.

## How it differs from an MDP

In an MDP (a Markov process with transitions, see [MDP](/about/en/students/mai/rl/terms/31-mdp/)) there is a state, there are transitions, there are consequences: an action changes the world, and you have to think several steps ahead. In the bandit there is none of the three. So the bandit is not about planning but about learning from payoffs: you try and see how much you got.

## How it looks in our course

Session 3: one run — 1000 sprints, seed 7 (a seed is the number that sets the randomness of a run), three arms. The course gives the averages of the arms, 0.3 / 0.8 / 1.3, in session 4. Arm C gives 0 with probability 0.1, 1 with probability 0.5 and 2 with probability 0.4, so its true average is 0 · 0.1 + 1 · 0.5 + 2 · 0.4 = 1.3. That is the ceiling of the return: the greedy policy in the same run gives 0.31, and “always the best arm” gives 1.30 (see [The oracle](/about/en/students/mai/rl/terms/85-orakul/)).

## Example

> The reference of session 3: three arms with averages 0.3 / 0.8 / 1.3. One sprint: you pull arm A — the coin gives a reward with an average of 0.3, say 0 — you update the estimate of arm A, and that is it: no plan for the future is needed, in the next sprint the world is the same. The arm does not change the world — only your estimate of the arm changes. A run is 1000 such sprints (seed 7). Hence the ceiling: you always pull C (average 1.3) — the return is 1.30 per sprint; the greedy policy in the same run scored 0.31, because it got stuck on A: the problem has no “what to do later”, there is only “which arm to rate higher”.

## A common mistake

Expecting MDP effects from the bandit: there is no horizon here and no chain of decisions. And second: confusing “the average payoff of an arm” with “the value of a state” — the bandit has no states at all (see [The value of a state V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)).
