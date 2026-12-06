---
title: "When a table, when a net"
group: "glubokoe"
order: 140
short: "\"Four rows of session 8: how many positions there are, whether they repeat and what comes out.\""
confusion: "\"With “function approximation”: there — why a function is needed, here — when a table still copes.\""
where:
  - title: "Session 8. How many records three games have"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. When a table, when a net"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. The price of representation"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

A value table works while positions repeat: then every new visit refines the estimate and memory accumulates. A net is needed where there are almost no repeats — there is nothing to remember, and the value has to be predicted. The three games of session 8 are exactly the border between the two approaches.

| Game | Records in the table | Do positions repeat | What comes out |
|---|---|---|---|
| Saper 4 × 4 | 64 923 pairs “position — cell” after 100 000 games | yes | the table accumulates and works |
| Tic-tac-toe | 5 478 reachable positions, 765 after symmetries; pairs “position — move” 16 167, after symmetries 3 307 | yes | fits into a spreadsheet |
| Chess | of the order of 10⁴⁷ positions | no: 2 667 pairs out of 376 431 repeated, that is 0.7 % | nothing to remember |
| Our net | 54 600 parameters | does not matter: the net answers an unfamiliar position too | the size of the net does not depend on the board |

## What follows from this

A table corrects a record only on a repeated visit: the pair came a second time — the estimate was corrected. While repeats exist, this is an honest way to learn. As soon as there are almost no repeats — in chess 0.7 % of pairs — the table grows, but the knowledge is not reused: the table learns not the game but separate games. Then a function is needed that generalises: guesses the estimate for a position that was not in the experience (see [Function approximation](/about/en/students/mai/rl/terms/67-approksimaciya-funkcii-cennosti/)). Behind this border the policy and the estimate split their roles — that is the page [Actor–critic: who chooses the actions and who evaluates them](/about/en/students/mai/rl/terms/68-ispolnitel-kritik/).

## What the switch to a net costs

A table in saper is tens of thousands of pairs and megabytes of memory. A net is 54 600 parameters, the checkpoint at 10 000 games weighs 886 217 bytes (less than a megabyte), and it works with any board. The price is stability: a net needs three supports — the experience buffer (see [Experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/)), the target net (see [The target net](/about/en/students/mai/rl/terms/09-celevaya-set/)) and the ε schedule (see [The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/)) — and without them training goes noticeably worse. More about DQN — on the page [DQN](/about/en/students/mai/rl/terms/97-dqn/).

## Example

> The fork where you stand in lab 1. Tic-tac-toe 3 × 3: 5 478 reachable positions, 765 after symmetries — over a thousand games of self-play every position is met dozens of times, repeats exist, therefore tabular TD(0) there is the mandatory part of the work and it works: the table accumulates and converges. Now imagine that the environment became chess. The first script to write would be a repeat counter — like `count_repeats8.py`: 50 random games give 376 431 encounters of pairs “position — move” and only 2 667 repeats — 0.7 %. Here is the selection criterion: count the share of repeats before choosing the memory. Repeats exist (a maze, saper with its 64 923 pairs, tic-tac-toe) — take a table. There are almost no repeats (chess) — a table has nothing to catch, take a function: 54 600 parameters, and remember the three supports — the buffer, the target net and the ε schedule, without which the training of a net goes noticeably worse.

## A common mistake

To believe that a table “generalises badly” and blame memory for it. A table can generalise — through repeats. The trouble is not the size but that in chess there are no repeats: there the table learns not the game but separate games.
