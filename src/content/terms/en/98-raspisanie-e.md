---
title: "The ε schedule"
group: "glubokoe"
order: 60
short: "\"ε that decreases in the course of training: at first more exploration, then less.\""
confusion: "\"With a fixed ε: here exploration is gradually switched off, not held at one level.\""
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

ε is the share of moves the agent makes at random instead of taking the best one by the current estimate. The ε schedule is the rule by which this share changes in the course of training; our counter is games: N is the game number, not a step of the environment (a game is two hundred and odd plies). Ours is linear: from 0.3 at the beginning to 0.01 after 100 000 games.

$$
\varepsilon = 0.3 - 0.29\cdot\left(\frac{N}{100\,000}\right)
$$

Read term by term: `N` is the game number, how many games have been played; 0.29 is how much ε will decrease over all 100 000 games; at the end of the schedule ε reaches 0.01. ε itself reads as a share: 0.3 is three moves out of ten at random.

## What it is needed for

With a fixed ε there are two troubles: at a large ε we walk at random too long and do not finish learning, at a small one we get stuck in our habits and do not learn about better options. The schedule solves both: at first exploration (we try what has not been checked yet), then exploitation (we take the best of what is found). This is the same “exploration and exploitation” as in bandits (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## The numbers of the session

Hence 0.2971 at a thousand games and 0.2710 at ten thousand — a tenth of the schedule has been passed. In the bandit part of the course ε was fixed (0.1), and there it worked: the task was shorter — in the bandit the agent picks one of the arms, not walks over the board, and there was no reason to fade. The estimate of the net is always computed at ε = 0, that is greedily: the schedule influences only training.

## Example

> We count ε at three points. The start, N = 0: ε = 0.300 — three moves out of ten at random. Checkpoint 10 000: ε = 0.3 − 0.29·(10 000/100 000) = 0.2710 — roughly every fourth move at random. The middle, N = 50 000: ε = 0.3 − 0.29·0.5 = 0.155 — roughly every sixth. The practical conclusion: continuing to train the net from the checkpoint 10 000, you continue from ε = 0.2710, not from 0.3 — the game counter rides in the checkpoint together with the weights; and having started from a completely new net with the old counter, you would get an untrained net with almost no exploration — there would be nothing to learn from from the very start.

## A common mistake

Confusing the ε schedule with “an ε that was picked”: the schedule is a dependence on the game number, not one value. And second: if you start training anew, with an untrained net, the game counter must be reset to zero — otherwise the agent will start from the middle of the schedule, with almost no exploration. If you continue from a checkpoint, the counter is continued: it lies in the file together with the weights (see [Checkpoint](/about/en/students/mai/rl/terms/103-chekpoint/)), otherwise ε will jump back to 0.3 on an already trained net.
