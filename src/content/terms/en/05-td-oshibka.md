---
title: "TD error"
group: "ocenivanie"
order: 190
short: "The difference between what the estimate promised and what came out: δ = y − Q."
confusion: "With the “learning error” in the sense of loss. Loss is an average over a batch (and depends on how it is computed), while the TD error is about one “state, action” pair at one moment in time. The update step comes out of exactly it."
where:
  - title: "Session 7. A micro-example on your fingers"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The TD error (the error over the difference in time, temporal-difference error) is the difference between the target `y`
and the current estimate `Q`:

```
δ = y − Q(s, a),      y = r + γ · max Q(s′, ·)
```

Read it term by term: `Q(s, a)` — our estimate of the choice “state, action”; `r` — the reward for the move just
made; `s′` — the state we ended up in; `γ` — the discount factor, how much
we value the future; `max Q(s′, ·)` — the estimate of the best continuation from `s′`. The first term of the target is
the reward, the second — the best estimate further on, taken with the discount ([The target of an update](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)).

If `δ > 0`, the estimate was too low; if `δ < 0` — too high. The error by itself means nothing —
what matters is that the learning step comes out of it.

## How the step comes out of it

```
Q(s, a) ← Q(s, a) + α · δ
```

`α` — the learning step: the share of the difference that the new estimate takes from the error ([α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)).
For a table this is literally a correction of one cell. For a net — a gradient step on the squared error, where the target
`y` is taken as a constant (semi-gradient), and the “expected” is computed by a copy of the weights — the target net
([Target net](/about/en/students/mai/rl/terms/09-celevaya-set/)).

## An example in numbers

The estimate of a cell was 0; it was opened, the game reached a win (+1), α = 0.1: `δ = 1 − 0 = 1`, the new estimate
`0 + 0.1 · 1 = 0.1`. If we had stepped on a mine (−1) at α = 0.9: `δ = −1 − 0 = −1`, the new estimate
`0 + 0.9 · (−1) = −0.9`. The size of α is seen directly in these numbers: in saper at ε = 0.1 (the share
of random probes) the base α = 0.1 gives 96.8 % of wins, and α = 0.9 — 89.5 %, because a bigger error
trembles and erases what has been learnt.

## A frequent mistake

To look only at `|δ|` and conclude “it got better”. The error can grow not because the
net plays worse, but because the scale of the Q estimates themselves grows. That is why the playing strength is measured
separately — win rate under a fixed protocol ([Win rate (the share of wins)](/about/en/students/mai/rl/terms/111-win-rate-dolya-pobed/)).
