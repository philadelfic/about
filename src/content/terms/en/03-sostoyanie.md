---
title: "State and observation"
group: "osnovy"
order: 90
short: "The state is everything needed to decide; the observation is what the agent actually sees."
confusion: "State with the board and with the picture. The board is the game; the state is the numbers the agent receives. Here the state is an 8 × 8 × 14 tensor, and part of the information of the position is deliberately absent from it."
where:
  - title: "Topic 03. The Markov decision process"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Session 8. State: the board → the 8 × 8 × 14 tensor"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The state is the set of information about the current situation that is enough to make decisions and
predict consequences. The observation is what the agent actually receives from the environment. If the
observation has everything needed, the state and the observation coincide, and such an environment is called Markov:
the future depends only on the current state, not on how we got into it
([The Markov property](/about/en/students/mai/rl/terms/34-markovskoe-svoystvo/)).

## Why the distinction matters

If the observation lacks part of the information, two different situations look the same to the agent.
A table whose key is the observation averages incompatible continuations and hits a ceiling:
that is exactly what happened in saper. Under one picture different mine placements hide — board 9
hides four placements, board 15 — six — and the 97 % ceiling grew not from the size of the table but from
the fact that the picture does not determine the mines. Formally such a task is not an MDP but a POMDP
([POMDP: an environment in which the picture does not determine the future](/about/en/students/mai/rl/terms/33-pomdp-sreda-v-kotoroy-kartinka-ne-opredelyaet-buduschee/), [The representation ceiling](/about/en/students/mai/rl/terms/70-potolok-predstavleniya/)).

## How it looks here

- saper: the state is a tuple of sixteen numbers (−1 closed, 0…8 how many mines nearby), there are no mines
  in the state itself;
- chess: the state is an 8 × 8 × 14 tensor (twelve piece channels, whose move, castling
  rights), 896 numbers per position in total; the history of moves and en passant are not in it;
- tic-tac-toe: nine numbers from the point of view of the side to move (1 — our mark, −1 — the opponent's, 0 — empty).

In all three cases the “state” is numbers, not a picture on the screen.
