---
title: "Self-play: the agent plays against itself"
group: "ocenivanie"
order: 170
short: "“The opponent is a second copy of the agent: the same table, but on the other side of the board.”"
confusion: "“With ‘evaluation against random’: in self-play the opponent learns together with us; in evaluation it is fixed.”"
where:
  - title: "Lab 1. The problem statement"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
  - title: "Lab 1. The run: self-play and saving"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
---

## What it is

Self-play is a training scheme in which the agent’s opponent is a second copy of the same agent:
two identical policies sit at the board, and both learn from games with each other.

## How it looks in our course

In lab 1 (tic-tac-toe) the agent plays against itself: the training goes over self-play
experience; the method is TD(0): the target of every correction is the estimate of the next
position of the same game, not the outcome of the game (the code applies the corrections after the
game is finished, walking over its steps; the general form of the temporal difference is on the
page [TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)), the base point — α = 0.1
(the share of the difference between the target and the estimate, see
[α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)), ε = 0.1,
10 000 episodes. The observation is nine numbers over the cells: 1 — your own mark, −1 — the
opponent’s mark, 0 — empty, and it is always recorded from the point of view of the one who moves.
So one table of estimates (see [Value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/))
serves both sides: “your own mark” is always +1, there is no need to flip signs by hand.

## Why it is needed

The opponent changes constantly: it learns too. So the environment in self-play is non-stationary
(see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/)), and training over
temporal differences evaluates the current pair of policies, not one fixed one.

## Example

> One self-play game in lab 1. The crosses (the agent) put a mark in the centre — the board is
> recorded from the crosses’ point of view: 1 — your own mark. The noughts (the second copy of the
> same agent) answer in a corner — the same board, but recorded from the noughts’ point of view:
> their mark also reads as +1. The game is finished, the crosses won: the last position gets
> z = +1. Then the code walks over the steps of the game and pulls every position towards the
> estimate of the next one with α = 0.1 — by the TD update, and not directly towards “the outcome
> of the game” (the outcome entered only the last position). This way both sides of the table
> learn from each other, 10 000 episodes. Strength is measured separately: against a fixed
> opponent and with ε = 0 — otherwise we measure exploration, not the learned policy.

## Common mistake

Thinking that in self-play “the opponent is the same agent”, and flipping signs by hand: then the
table learns on someone else’s positions. And second — mixing self-play up with evaluation against
a fixed opponent: in evaluation ε = 0 (ε — the share of steps given to chance, see
[ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)), otherwise we measure
exploration, not the learned policy.
