---
title: "Fixed point"
group: "ocenivanie"
order: 70
short: "“The table a pass no longer changes: the Bellman operator has exactly one — and that is v_π.”"
confusion: "“With the ‘optimal policy’: the fixed point is about estimates, the optimal policy — about the rule of choosing.”"
where:
  - title: "Topic 04. Why the iterations can be believed"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. When to stop"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

A fixed point — a table of estimates that a pass no longer changes: T v = v. Here T — the Bellman
operator (the rule of recomputing the table), v — the table of estimates itself. The Bellman
operator has exactly one such point, and it is precisely v_π — the true value of the states for the
policy π we are evaluating.

## How it is used

In practice you never land in it: you compute while the changes are small. So “reaching the fixed
point” in practice means “stopping with sufficient precision” — see the page
[The measure of movement and the stopping threshold](/about/en/students/mai/rl/terms/50-mera-dvizheniya-i-porog-ostanovki/).

## The numbers of the session

The residual error of a stopped estimate does not exceed γ/(1 − γ) · θ, where θ — the stopping
threshold (the largest change per pass that we still consider negligible), and γ — the discount
factor. At γ = 0.9 that is 9θ: with a threshold of 0.1 the estimate can differ from the limit by
almost 0.9 — that is why the threshold is chosen from the required precision, not “by eye”.

On the 3 × 4 maze this is visible directly: the “always right” rule converges to v(S6) = −3.21,
while on stopping at θ = 0.1 S6 stands at −2.85 — an error of 0.36, inside the bound of 0.9.

## Example

> Let us see how “reaching the fixed point” looks in practice. We evaluate “always right”, the
> threshold θ = 0.1. On the 16th pass the largest change over all the cells is 0.09: less than the
> threshold, we stop. In S6 at that moment stands −2.85, although the fixed point for this rule is
> −3.21: we stopped 0.36 from the limit. The bound promised no more than γ/(1−γ)·θ = 9 · 0.1 = 0.9
> — the actual error is three times smaller than promised. Moral: “reaching the fixed point” is
> impossible; you can stop with a known guarantee. Need an error no worse than 0.2? Set the
> threshold around 0.02 (the bound 9θ = 0.18), not “by eye”.

## Common mistake

Mixing the fixed point up with the optimal table. The fixed point — the limit of the iterations for
the chosen policy; the optimal table will come out if the equation has the maximum over actions
instead of the mean over the policy.
