---
title: "The ladder of games"
group: "izmereniya"
order: 110
short: "\"A measurement by steps: 10 → 100 → 1 000 → 10 000 → 100 000 games and the share of wins at each.\""
confusion: "\"With the “ceiling of 97 %”: the ladder shows the growth, the ceiling — its limit.\""
where:
  - title: "Session 7. The ladder of games"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Lab 1. Four training volumes"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
---

## What it is

The ladder of games is a measurement by steps: 10 → 100 → 1 000 → 10 000 → 100 000 games of training. After each step the agent plays without random probes (greedily: takes the best move by its estimate), and we look at what quality of play it has reached. “Pairs in the table” is the number of records in the value table, that is, how many different pairs “state — action” the agent has seen (see [The value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/)).

## Why it is needed

It is visible where the jump happens and where the table simply accumulates. This is a cheap way to distinguish “little data” from the ceiling of the task: if at the last step there is no growth, the matter is not in the number of games but in the task running into the ceiling of representation (see [The ceiling of representation](/about/en/students/mai/rl/terms/70-potolok-predstavleniya/)).

## How it looks here

Saper: without training the agent plays at the level of a random player — 0.5 %; then by steps: 10 games — 1.2 % (39 pairs in the table), 100 — 1.5 % (342), 1 000 — 16.4 % (2 575), 10 000 — 68.6 % (21 914), 100 000 — 96.8 % (64 923).

## Example

> We read the saper ladder as three diagnoses. 10 games — 39 records out of 64 923: “has not seen the board yet”, not “learns badly” — the first games end with a mine on the second or third move, interesting positions are never reached. The jump between 1 000 (16.4 %) and 10 000 (68.6 %): here the table filled up, and the growth started. The shelf 96.8 % → 97.1 %: the growth has ended — the matter is not the number of games but the ceiling of representation (saper is not Markov, one picture hides up to 36 mine placements). A household analogy: by the first ten problems from a problem book one cannot judge whether a person has learned the course — but a ladder of five volumes shows both where the growth is and where the ceiling is.

## A common mistake

To read the ladder as “the agent learns badly at small numbers”: thirty-nine records in the table is not a strategy yet but first impressions: the first games almost all end with a mine on the second or third move, so only the initial observations get into the table. And the second one: to confuse the ladder with the ceiling of 97.1 %: the ladder shows the growth, the ceiling — its limit.
