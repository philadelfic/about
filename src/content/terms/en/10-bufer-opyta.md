---
title: "Experience buffer"
group: "glubokoe"
order: 120
short: "A store of the last transitions “state, action, reward, next state”; random batches are taken from it."
confusion: "With the “memory of the agent”. Memory is the weights or the table; the buffer is a consumable of training, it is not put into the checkpoint and is not needed for play."
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. Five misconceptions"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

The experience buffer is a store of the last transitions on which the net learns. A transition is one record:
a state, an action, a reward and the next state ([Experience (a transition)](/about/en/students/mai/rl/terms/55-opyt-perehod/)). The agent plays a game, and
the steps go in a row: each next one resembles the previous one. If one learns on them as they are, the net will learn
not the game but one concrete sequence. The experience buffer cures that: transitions are put into the buffer
(in our case — the last 100 000 steps), and training takes random batches of 64 transitions from it, shuffling
the past with the present ([Batch](/about/en/students/mai/rl/terms/100-batch/)).

## What else it is for

- the same transition can be used many times (the data is scarce — it is expensive);
- a batch from different games makes the gradient step less noisy.

## Subtleties

While the buffer is not full (in our case the first 1 000 steps are warmup, [Warmup](/about/en/students/mai/rl/terms/101-razogrev-warmup/)), learning is almost
pointless: the first batches are almost identical. And for the terminal transition (`done = 1`,
[Terminal state](/about/en/students/mai/rl/terms/22-terminalnoe-sostoyanie/)) the target is computed as `y = r`, and no mask is built for it: `−∞ · 0`
gives `NaN` — “not a number” that breaks the net ([The mask of legal moves](/about/en/students/mai/rl/terms/18-maska-legalnyh-hodov/)).
