---
title: "POMDP: an environment where the picture does not determine the future"
group: "osnovy"
order: 260
short: "“The observation is incomplete: different mines can hide behind the same picture.”"
confusion: "“With the MDP: in an MDP the state is enough, in a POMDP the observation is incomplete and the environment is not Markov.”"
where:
  - title: "Session 7. The ceiling: why 97 %, not 100 %"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 7. How many states there are in total"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

A POMDP — a partially observable decision process: an environment in which the observation does not
determine the future. The observation — what the agent sees (for example, the picture of the
board); behind the same picture different continuations can hide, so for the agent the environment
is not Markov (see [The Markov property](/about/en/students/mai/rl/terms/34-markovskoe-svoystvo/)).

## Why it matters

In an MDP (see [MDP](/about/en/students/mai/rl/terms/31-mdp/)) the state is enough to predict the
future. In a POMDP it is not enough: the estimate has to be averaged over different continuations,
and the agent runs into a quality ceiling — the best percentage of wins it can possibly collect.
The Minesweeper of session 7 is exactly such a case: the mines are not visible on the board, and
the same picture can end both in a win and in a mine.

## The numbers of the session

There are 120 arrangements of mines on the 4 × 4 field, 1 965 960 true MDP states, and 1 482 870
distinguishable observations (the pictures the agent sees). “Observation, action” pairs in
principle — 12 638 204. The gap between the “states of the world” and the “pictures of the agent”
is the price of partial observability.

## Example

> The control field 39 from session 7: behind one picture 36 arrangements of mines are compatible,
> and the best cell is safe in 33 of them. The “exact” chance of this cell — 33/36 ≈ 0.917, while
> the table shows 0.994: it takes the maximum over the arrangements, that is the one where the
> cell is safe, and does not pay for the other 3. The outcome of the session — over twenty
> thousand games all 580 defeats happened exactly in such ambiguous positions and not one — on a
> cell with the estimate +1.000: the picture does not determine the mines, and this is not a bug of
> the table but a property of the world.

## Common mistake

Thinking the small table is to blame. A million games of training do not help: the ceiling of
97.1 % is set not by the size of the memory but by the picture not determining the mines. The
conclusion of the course: the ceiling is not in the number of games but in the positions where the
observation is incomplete.
