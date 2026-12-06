---
title: "Value table"
group: "ocenivanie"
order: 310
short: "“A table ‘state × action → number’: the memory of a tabular agent instead of a net.”"
confusion: "“With a ‘table of states’: that one stores values — numbers, not transitions.”"
where:
  - title: "Session 7. The Q table and the TD update"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 8. Why not everything fits into a table"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. The table: knowledge is records"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

A value table — the memory of an agent that learns over a table: a dictionary in which one number
lies behind the key “state, action” — the estimate Q(s, a), how much it costs to make move a in
position s ([Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)). A record
appears when the agent came to this pair for the first time and is corrected when it came again.
Why it is needed: while there are not too many positions, this is the simplest way to store
estimates — compute once and keep using it.

## What it gives and what it does not

The strength of a table is in repeats: meeting the same position again, the agent learns faster,
because it corrects an already accumulated estimate instead of starting from zero. But a table
does not scale: in chess there are of the order of 10⁴³–10⁴⁷ positions (the first estimate of
10⁴³ was given by Shannon, the modern count of legal positions is about 5·10⁴⁴), while repeating
pairs are 0.7 %: over 50 random games, out of 376 431 occurrences of “position — move” pairs only
2 667 repeated. There is nothing to memorise — and a table does not help here.

## How it looks in our course

Minesweeper after 100 000 games of training: 64 923 “position — cell” pairs — these are megabytes,
and the table works. Tic-tac-toe: 5 478 reachable positions, 765 after symmetries (already taking
position canonicalisation into account, [Canonicalisation](/about/en/students/mai/rl/terms/71-kanonizaciya/)),
16 167 pairs, 3 307 pairs after symmetries — it fits into an Excel sheet.

## Example

> A value table in Python — an ordinary dictionary:
> ```python
> Q = {}                                    # the value table
> Q[("S6", "right")] = 0.0                  # first visit — the record is born
> Q[("S6", "right")] += 0.1 * (4.58 - 0.0)  # TD step: a correction of one cell
> len(Q)   # Minesweeper after 100 000 games: 64 923 records — megabytes, and still a table
> ```
> Tic-tac-toe: 3 307 pairs after canonicalisation — it fits into an Excel sheet. Chess: out of
> 376 431 pairs only 2 667 repeated in 50 games (0.7 %) — there is nothing to store, and the table
> corrects a record only on a repeat visit.

## Common mistake

Mixing the value table up with the transition table: the first stores estimates (how much a move
costs), the second — the probabilities of the environment (where we end up and how much we get,
see [Transition probability](/about/en/students/mai/rl/terms/35-veroyatnost-perehoda/)). And
second: complaining that the table “generalises poorly”: it generalises only through repeats, and
there will always be many new states. The way out — replace the table with a net,
[When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).
