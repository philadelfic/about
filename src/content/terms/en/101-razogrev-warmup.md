---
title: "Warmup"
group: "glubokoe"
order: 90
short: "\"In the first steps the agent only fills the buffer and does not learn anything yet.\""
confusion: "\"With the “zero net”: before the warmup the net is not random, it is not trained yet.\""
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

Warmup is the first steps of a game, when the agent does not learn yet: it only accumulates transitions in the experience buffer (see [Experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/)). Our warmup is 1 000 steps.

## Why it is needed

A batch (see [Batch](/about/en/students/mai/rl/terms/100-batch/)) cannot be assembled while there are no transitions in the buffer. If training starts on the very first batch, it is assembled from almost identical first steps of one game, and the net learns only the beginning of a game — not the game.

## How it looks here

During the first 1 000 steps the agent plays ε-greedily (see [The ε-greedy strategy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)): it takes the best move by the current estimate, but with a share ε of random moves. The buffer fills up, the net is not touched meanwhile — in the code of the course all its parameters are simply zeroed (`zero_weights`), so it is deterministic and, with equal estimates, always takes the first legal move by index. We later evaluated such a “zero” net as a baseline: 29.0 % of wins against a random player, 29 wins, 53 draws and 18 losses over 100 games.

## Example

> Warmup in numbers: 1 000 steps is about five games (the average game lasts a little over two hundred plies). All five games the agent plays ε-greedily, with ε = 0.3, but never learns: the buffer only accumulates transitions. At step 1 001 the first training happens — a batch of 64 random transitions. While the warmup was going, the zero net was already evaluated as a baseline: 29 wins, 53 draws, 18 losses out of 100 — 29.0 % against a random player. Why an “untrained” net has wins at all: with equal (zero) estimates it always takes the first legal move by index — that is a fixed mechanical strategy, and a random opponent sometimes buries its own pieces. The net is not smart — it is simply not chaotic; the difference between “not trained” and “random” is worth 29 % of wins.

## A common mistake

To believe that “before the warmup the net is random”. The net is not random — it is not trained: with equal estimates it picks the first legal move by index, that is, it plays by a fixed rule, not at random. And the second one: skip the warmup and start learning on the very first batch — then the net learns the beginning of a game and estimates all positions the same.
