---
title: "Value function approximation"
group: "ocenivanie"
order: 290
short: "“Replace the table with a function: it generalises over similar states but loses convergence guarantees.”"
confusion: "“With a ‘value table’: a function is a generalisation of the table, not a replacement of the numbers in it.”"
where:
  - title: "Topic 05. Approximation: table → function"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 8. When a table, when a net"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. The price of representation"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

Value function approximation — replacing the table of estimates with a function: a state goes in,
an estimate comes out. A table lists states and keeps a ready number for each; a function
generalises over similar ones and stores not numbers but weights (the numbers the estimate is
computed from) — there are far fewer of them, and they are shared by all states.

## What changes

Scale and generalisation appear: in chess there are of the order of 10⁴⁷ positions, and our net
has 54 600 parameters — the size of the net does not depend on the number of positions, and the
same net works with any board. But the convergence guarantees are lost: a table’s training
converges to the correct estimates (see
[Compression](/about/en/students/mai/rl/terms/45-szhatie/)), while a net has no such guarantee —
after a step all the weights change at once, and a “correct cell” can no longer be singled out.
The contrast in our numbers: a Minesweeper table — 64 923 separate numbers, one per
“position — move” pair; a chess net — 54 600 shared weights over all positions at once.

## How it looks in our course

One line changes in the code: it was `self.table[(s, a)]` — it became `self.net(state_tensor)`.
The rest of the training does not change: the same TD update (see
[The TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)), the same ε-greedy policy (see
[ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)), the same self-play
(see [Self-play: the agent plays against itself](/about/en/students/mai/rl/terms/56-self-play-agent-igraet-sam-s-soboy/)).

The numbers of the session show why this is needed: a table in Minesweeper 4 × 4 swelled to
64 923 pairs, while in chess the table does not grow from memory — there are almost no repeats:
out of 376 431 “position — move” pairs in 50 random games only 2 667 repeated, that is 0.7 %.
There is nothing to store, so one has to predict.

## Example

> A table: Q[“position A”, “knight f3”] = 0.3 and Q[“position B”, “knight f3”] = 0.3 — two
> different cells, even if the positions are similar; each learns separately, and an unfamiliar
> position is a zero without history for the table. A net: one set of 54 600 weights computes an
> estimate of any position from its features — a new position gets a meaningful prediction right
> away. The other side: change one weight — the estimates of all similar positions shift at once,
> and the error of one game “smears” over the neighbours. There are no tabular convergence
> guarantees for this.

## Common mistake

Mixing approximation up with memorisation: a function does not store positions, it computes the
estimate from the features of the state. And second: thinking that a net gives exact estimates —
it approximates them, and it has none of the tabular convergence guarantees. More on when to
choose what — on the page
[When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).
