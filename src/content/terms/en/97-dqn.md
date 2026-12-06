---
title: "DQN"
group: "glubokoe"
order: 50
short: "\"Q-learning whose estimate is predicted by a net instead of a table; stability is held by three supports.\""
confusion: "\"With Q-learning: the rule is the same, only where the estimate is kept changes — in the weights, not in the cells.\""
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. One line instead of a table"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. One TD transition"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

DQN is Q-learning (see [Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)) in which the estimate Q(s, a) (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)) is predicted by a neural net, not a table. The learning rule itself does not change: the target is the same as in the table. Only where the estimate is kept and what is updated changes — not a cell of the table but the weights of the net.

Why it is needed: a table works while positions repeat. In chess there are about 10⁴⁷ positions, and only 2 667 pairs “position — move” repeated out of 376 431 — 0.7 %. A table in chess dies not from memory but from the absence of repeats: it can correct a record only at a repeated visit, and there are almost no repeats — there is nothing to learn from. Then the value has to be predicted — that is what DQN does. More about the border — on the page [When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).

## The three supports

1. **The experience buffer** (see [The experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/)) — a hundred thousand last steps: without it the moves of one game in a row resemble one another, and the net will learn one path, not the game.
2. **The target net** (see [The target net](/about/en/students/mai/rl/terms/09-celevaya-set/)) — a frozen copy of the weights, rewritten every 500 steps: without it the target is computed by the same net we are editing, and the target runs away at every step.
3. **The ε schedule** (see [The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/)) — the share of random moves goes from 0.3 to 0.01: without it either always at random, or we always take the best move by the current estimate and never learn anything new.

For scale: in the original paper of Mnih et al., 2015 the buffer is a million frames, the target net is rewritten once in 10 000 steps, ε falls from 1 to 0.1; our numbers are humbler, because the task is humbler too.

The three supports raise the stability of training: without them DQN learns noticeably worse, though the formula is the same.

## How it looks in our course

In the code one line changes: it was `self.table[(s, a)]` — it became `self.net(state_tensor)`. Everything else in training stays the same: the same TD formula, the same ε-greedy policy, the same self-play of the net. The state is a tensor 8 × 8 × 14, the output of the net is 4 672 estimates — 64 cells × 73 ways to move, the net has 54 600 weights.

Training went from the zero net: it has 29.0 % wins against a random player, the net after 10 000 games — 6.4 %. That is not a breakdown: ten thousand games is a tenth of the schedule, and we broke the ready strategy “the first legal move” and are building our own.

## Example

> A position after the fifteenth move was met for the first time. The table: `self.table[(s, a)]` would have returned 0 — a new key in saper also answered zero, “I do not know”. The net: one forward pass — and for all 4 672 moves at once there are estimates, for example Q(b1c3) = 0.02 and Q(e2e4) = −0.01 — there is an answer even for a move that was not in the experience: “judging by similar positions”. Training — the same formula as the table's. The agent played move a, received r = −0.005 (the penalty per move); the target net promises on the next position the best answer 0.40, so the target is y = −0.005 + 0.99·0.40 = 0.391. The current estimate 0.35 falls short by 0.041 — the weights shift so that Q(s, a) grows towards 0.391. In a table the same work would be done by the record Q ← Q + α·(y − Q); here instead of one cell the weights are edited — and at once for all similar positions.

## A common mistake

Confusing DQN with “Q-learning in a neural net” and thinking the difference is only in the architecture of the net. The difference is in stability: without the three supports training goes noticeably worse, though the formula is the same. And second: thinking that the supports give a guarantee of convergence — that training will surely stop jumping and find a stable estimate. They give no guarantee: stability is higher, but not absolute.
