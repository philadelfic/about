---
title: "The rule of corridors"
group: "izmereniya"
order: 60
short: "The corridors overlap — we write “hint”; they have diverged — we write “difference”."
confusion: "With a conclusion based on one median: “hint” and “difference” are about the overlap of corridors, not about the difference of numbers."
where:
  - title: "Session 5. The rule of corridors"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 4. How to compare two strategies"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
  - title: "Session 5. What the tournament showed"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The rule of corridors is the rule by which a conclusion over two sets of numbers is formulated. The corridors overlap — they have a common section — we write “hint”, “direction”, “in that direction”; the corridors have diverged — we write “difference”, and we write it boldly. The words “hint” and “difference” were introduced officially at session 5.

## Why it is needed

So as not to pass the noise off as a conclusion. The width of the corridor sets which difference is distinguishable at all: a difference of one point with a corridor of ten points is not a difference, it is noise. The corridors themselves are the [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/), and they can be compared only with the same world and the same number of seeds (see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)).

## How it looks here

A configuration is a strategy with given values of the knobs (see [Strategy configuration](/about/en/students/mai/rl/terms/91-konfiguraciya-strategii/)). On one world — 1: config 5 (UCB c 1 · α 0.1) — 75 % [74–78], config 6 (UCB c 2 · 1/n) — 67 % [66–68], config 9 (ε 0.1 · α 0.3) — 67 % [64–69]. The corridors [74–78] and [66–68] do not overlap — that is a difference. The corridors [66–68] and [64–69] overlap — that is a hint. And config 5 on world 1 (75 % [74–78]) against the same config 5 on world 2 (66 % [61–69]) — these are different worlds, one does not compare like that.

## Example

> You report on two configs on one world: A — 71 % [69–73], B — 67 % [66–68]. Do the corridors overlap on the section 69–68? No: the upper edge of B is 68, the lower edge of A is 69, the sections do not touch — we write “difference” and stand behind it. Another pair on the same world: C — 67 % [64–69] against B — 67 % [66–68]: the corridors overlap almost entirely, the honest word is “a hint, in that direction”. And if a neighbour brought a “difference” of his config from another world — 71 % there against 67 % here — that is not a difference of strategies but a difference of worlds: enforce the condition, let him run on the same world.

## A common mistake

To compare medians without looking at the corridors. And the second one: to compare corridors taken from different worlds: corridors are comparable only with the same world and the same number of seeds.
