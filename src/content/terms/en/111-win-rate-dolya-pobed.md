---
title: "Win rate (the share of wins)"
group: "izmereniya"
order: 70
short: "\"The share of wins on a fixed protocol: the main number by which a trained agent is judged.\""
confusion: "\"With the share of the best in the bandit: the idea is the same — the share of correct choices, but the “best” arm in a moving world changes with time, while in a standing one it is one forever.\""
where:
  - title: "Session 8. The ladder: 29.0 % → 4.4 % → 6.4 %"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Lab 1. Requirements on the numbers"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
---

## What it is

Win rate (the share of wins) — the share of games won by the agent on a fixed protocol: against whom, how many games, with which seed, at which ε (ε is the share of moves played at random). This is the main number by which a trained agent is judged.

## Why the protocol must be fixed

Otherwise the number is incomparable: a neighbour may have a different protocol — and his win rate speaks about something else. A win, a draw and a loss are different outcomes, therefore “wins with half the draws” is already another number: the zero net has 29.0 % of wins, but 55.5 % of points if a draw counts as half a point.

## How it looks here

The zero net (not yet trained) against a random opponent: 29 wins, 53 draws, 18 losses over a hundred games — 29.0 % of wins, or 55.5 % if draws count as half a point. After 10 000 games of training (the checkpoint of 10 000, see [Checkpoint](/about/en/students/mai/rl/terms/103-chekpoint/)): 64 wins, 700 draws, 236 losses over 1 000 games — 6.4 % of wins, or 41.4 % of points if draws count as half a point.

## Example

> The protocol is one: 60 evaluation games against a random player, ε = 0, the colours alternate. The score: 20 wins, 30 draws, 10 losses. The win rate is 20/60 = 33.3 %. By points with draws as half a point: (20 + 15) / 60 = 58.3 % — and that is already another number about the same match, as in session 8: 29.0 % of wins against 55.5 % of points for the zero net. Change the number of games or switch ε on — and comparing with the former number is impossible: this is a different protocol, and win rate lives only on a fixed one.

## A common mistake

To look at the win rate instead of the quality of play: 6.4 % against a random player is almost nothing, and the honest frame of the session is exactly about that. And the second one: to count the win rate at ε > 0 — then we measure exploration, not the learned strategy; evaluation games are always played at ε = 0, that is, greedily (see [The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/)).
