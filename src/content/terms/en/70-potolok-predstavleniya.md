---
title: "The representation ceiling"
group: "ocenivanie"
order: 320
short: "“The limit of a tabular agent: however much you improve, you do not get above the ceiling — 97 % in Minesweeper.”"
confusion: "“With the ‘ceiling of a net’: 97 % is the limit of the table’s memory, not the limit of the method.”"
where:
  - title: "Session 7. The ceiling: why 97 %, not 100 %"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 7. How many states there are in total"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

The representation ceiling — the limit of quality that the chosen representation of the state
reaches. The representation is what the agent sees: a picture of the board, a set of numbers, the
board folded into a row. If the representation does not let one situation be told from another,
the quality cannot be raised, however many games you train.

## Where it comes from

From the incompleteness of the state. If the picture does not determine the future (see
[POMDP: an environment where the picture does not determine the future](/about/en/students/mai/rl/terms/33-pomdp-sreda-v-kotoroy-kartinka-ne-opredelyaet-buduschee/)),
the same picture can mean different continuations of the game, and the table has to average
incompatible continuations. No number of games fixes this: the ceiling is set by how the task is
built, not by the amount of memory. Why know this: so as not to look for the cause of failure in
your code — if you hit the ceiling, it is not the training that needs fixing but the
representation.

## The numbers of the session

Minesweeper 4 × 4: 97.09 % on 100 000 games of training against 97.07 % on 1 000 000 — no growth,
a difference of +0.02 percentage points with an error of 0.075 percentage points, that is within
the noise. States in the full description of the task ([MDP](/about/en/students/mai/rl/terms/31-mdp/))
— 1 965 960, while distinguishable observations, that is the pictures the agent sees, — 1 482 870:
that is where the ceiling came from.

## Example

> Minesweeper 4 × 4 with an impoverished representation: the agent sees only “how many cells are
> open” (0–15). A position with the digit “3” and a position with the digit “1” are
> indistinguishable for it — both states look like “k cells open”. A table over such a
> representation averages incompatible continuations (in one cell it is safe, in another there is
> a mine) and runs into the win share of random play, however many games you train. Give the agent
> the picture of the board back — the same method reaches 97.1 %. The ceiling moved together with
> the representation, not with the algorithm.

## Common mistake

Looking for the ceiling in the size of the table or in the number of games: it is in the positions
where the observation is incomplete — the table can grow as much as it likes, and the ceiling will
remain. And second: mixing the representation ceiling up with the ceiling of the method — 97.1 %
is the limit of the table’s memory, not the limit of training as such.
