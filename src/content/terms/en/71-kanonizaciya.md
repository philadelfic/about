---
title: "Canonicalisation"
group: "ocenivanie"
order: 330
short: "“Bringing different records of one position to one form: otherwise the table counts the same thing as different states.”"
confusion: "“With ‘input normalisation of a net’: canonicalisation is about the state key, normalisation — about the numbers on the input.”"
where:
  - title: "Lab 1. Canonicalisation"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
  - title: "Lab 1. Canonicalisation: why 765"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
---

## What it is

Canonicalisation — bringing different records of one position to one form. A 3 × 3 square board
has eight symmetries, and one position is written in eight ways. The canonical record is the
smallest of the eight: the records are compared as strings and the smallest is taken. In the value
table ([Value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/)) such a position lies
under one key, so rotated and mirrored variants of the same position are one record, not eight.

## Why it is needed

Without canonicalisation the table learns anew on every rotation: symmetric records of one
position would count as different states, and accumulated knowledge would not be reused. Simply
put, the agent would relearn what it already knows — only from a board turned the other way.

## The numbers of the session

Tic-tac-toe 3 × 3: 5 478 reachable positions, 765 after symmetries, 16 167 “position — move”
pairs, 3 307 pairs after symmetries. Eight symmetries — four rotations (0°, 90°, 180°, 270°) and
four reflections (vertical, horizontal and two diagonal axes). A position is written as a string
of nine symbols: x, o and a dot on an empty cell. There is no separate “whose move” mark in the
record: the board is always written from the point of view of the one who moves.

## Example

> Tic-tac-toe, the position “X in the top-left corner, O in the middle of the top row” — the
> string “xo…….”. The eight symmetries of the board give eight different records (checked by
> enumeration in Python): “xo…….”, “..x..o…”, “…..o..x”, “…o..x..”, “…….ox”, “.ox……”,
> “……xo.”, “..x.o….”. The canonical record is the smallest of the eight strings: “…….ox”. In
> the table there is one of it, instead of eight records learned separately on the rotations of
> the same position.

## Common mistake

Canonicalising only when reading, and writing under a raw key: then the table will grow to 5 478
records and stop generalising — exactly the rake everyone stumbles over in lab 1 (tic-tac-toe).
And second: forgetting the side of the move: it does not participate in the record, the mark is
always from the point of view of the one who moves.
