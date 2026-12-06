---
title: "Episodic and continuing tasks"
group: "osnovy"
order: 320
short: "“There is an end — or there is not: in Minesweeper a game ends, in chess a game can be played out to infinity.”"
confusion: "“With a game of chess: playing chess is episodic for a human, but in our environment there is no end of moves.”"
where:
  - title: "Topic 03. An episodic task"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. A continuing task"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

Two kinds of tasks:

- **episodic** — the interaction has an end, a terminal state exists;
- **continuing** — there is no end, a terminal state never happens.

## What follows from this

In an episodic task γ = 1 is allowed (γ — the discount factor, the weight of the future rewards):
the sum of rewards is finite and converges. In a continuing one γ must be less than one — at γ = 1
the sum diverges and the value becomes infinite. In numbers: eternal −1s at γ = 1 cost −∞, and at
γ = 0.9 — exactly −10, because 1/(1 − 0.9) = 10 steps of horizon. And a game of Minesweeper is no
longer than fourteen moves, the sum is finite, so there γ = 1 is honest.

## How it looks in our course

Episodic: the maze, a game of chess, a taxi ride, a shift of the vehicle fleet. Continuing: the
climate in a building, a data centre, a trading algorithm, fleet management.

## Example

> A numerical example: a climate sensor pays −1 for every step of regulation, the task has no end.
> At γ = 1 the total score −1 − 1 − 1 + … does not end: the estimate goes to −∞, and there is
> nothing to compare policies with. At γ = 0.9 an “eternal series of minuses” costs a finite −10 (a
> geometric series with the ratio 1/(1 − 0.9) = 10 — that is the horizon from the term
> “The horizon 1/(1−γ)”). Minesweeper from session 7 — the opposite case: a game is no longer than
> 14 moves, the reward comes once at the end, the sum is finite — γ = 1 is allowed and even more
> honest: all the moves of the chain are equal in worth.

## Common mistake

Considering episodicity a property of the system itself. It is a property of how we state the task:
a vehicle-fleet shift is an episode for training, while the fleet itself drives every day without an
end. And the second: in chess a game ends for a human, but in our chess environment the episode is
cut off by the environment itself — a material advantage of more than five pieces or fifty
half-moves without a capture.
