---
title: "α: the learning step"
group: "ocenivanie"
order: 220
short: "“The share of the ‘target − estimate’ difference taken into the estimate in one step: the speed of forgetting.”"
confusion: "“With γ: α is how fast we forget, γ is how far we look.”"
where:
  - title: "Topic 05. The learning step α: a share of the difference"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 7. α — the speed of forgetting"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

α — the learning step: the share of the “target − estimate” difference taken into the estimate in
one step.

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\bigl(y - Q(s,a)\bigr)
$$

Q(s, a) — the estimate of the pair “state s, action a”, y — the update target, that is the number
the estimate is pulled towards (see
[The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)).

## What it actually does

It controls the speed of forgetting. At α = 1 the estimate is replaced by the target every time;
at α = 0.1 — by a tenth of the difference; at α = 0.001 the table barely moves: it absorbs new
successes slowly, and old mistakes sit in it. The mechanism is simple: a measurement k steps old
weighs α(1 − α)^k — at α = 0.1 a measurement ten steps old weighs 0.035, and a fifty-step one —
0.0005; over the whole older history, together with the starting estimate Q₀, the share
(1 − α)^k remains — after ten steps a third of it is left (0.35).

## How it looks in our course

Minesweeper 4 × 4, with ε = 0.1 (ε — the share of steps given to chance): α = 0.001 — 66.9 % of
wins, α = 0.1 — 96.8 %, α = 0.9 — 89.5 %. Both edges are bad, but differently: on the left the
table does not have time to learn, on the right it trembles and the last game erases what was
learned. The base point of lab 1 — α = 0.1.

## Example

> The multi-armed bandit (the tournament of policies). A lever’s estimate was 5, and the lever
> started steadily bringing 7. At α = 0.1 the estimate crawls: 5.20 → 5.38 → 5.54 → 5.69 → 5.82 →
> … towards 7. Take α = 1 — after the very first reward the estimate jumps to 7 and then trembles
> with every outlier; α = 0.001 — and after five rewards the estimate barely moves (5.01). The
> “speed of forgetting” is visible in the weights: at α = 0.1 a measurement ten sprints old weighs
> α·0.9¹⁰ ≈ 0.035, a fifty-sprint one — α·0.9⁵⁰ ≈ 0.0005, and the whole older history together
> with the starting estimate — the share 0.9¹⁰ ≈ 0.35.

## Common mistake

Mixing α up with γ (see [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)):
α is how fast we forget, γ is how far we look. And second: taking α “by default” and not testing
it: in lab 1 the study of α = 0.05 and 0.5 against the base 0.1 is a mandatory part of the work.
