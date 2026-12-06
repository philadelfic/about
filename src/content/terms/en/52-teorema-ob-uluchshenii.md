---
title: "The policy improvement theorem"
group: "ocenivanie"
order: 130
short: "“If you act greedily with respect to the estimates, no cell gets worse: the foundation the whole training stands on.”"
confusion: "“With the ‘optimality theorem’: improvement guarantees ‘no worse’, optimality means ‘better than everyone’.”"
where:
  - title: "Topic 04. Policy improvement: greedy over Q"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

The policy improvement theorem: if you act greedily — in every cell taking the action with the
highest estimate q_π (the action value under the current policy π) — then in no cell does it get
worse than it was under policy π. “Greedily” here means “always taking the best of what is
available”, see [Greedy improvement](/about/en/students/mai/rl/terms/51-zhadnoe-uluchshenie/).

## Why it is needed

This is the pillar of the whole training: it settles the question “won’t replacing the policy make
things worse?”. The answer is no, so you can improve as many times as you like.

## Limits

The guarantee is exactly “no worse”, not “better than everyone”. Optimality comes from a different
step: while greedy improvement changes the policy, we continue; when it stops changing it, we are
looking at the optimal policy. The loop necessarily ends: in the maze there are 4¹¹ “one action per
cell” rules in total, and improvement forbids getting worse — so while the rule keeps changing,
the values grow, and a growing sequence over a finite number of rules must stop.

On the 3 × 4 maze this is visible in numbers: v(S6) = −3.21 under the “always right” rule, 3.23
after the first greedy step, 3.40 after the second one. The values never dropped anywhere.

## Example

> The ladder of improvements in S6: the start “always right” — v = −3.21. The first greedy step
> (down in S1–S8, right in S9–S11) — after recomputation v = 3.23. The second step — v = 3.40, and
> the greedy choice no longer changes a single cell: the loop is over. Not a single cell on this
> ladder dropped — that is exactly the guarantee of the theorem. A counterexample to “greed always
> gives the optimum”: if you stop the evaluation early (θ = 0.1, in S6 −2.85 instead of −3.21),
> then q over such a raw map is ↑ −5.80, ↓ 1.24, → −2.90: the numbers are different, but luckily
> the maximum is the same. The evaluation must be honest — otherwise greed walks over a wrong map.

## Common mistake

Reading the theorem as “greed always gives the optimum”. That holds only together with the
caveat: the evaluation must be correct first. If the estimate is wrong, improving over it can lead
astray — which is why evaluation and improvement take turns instead of jumping straight to greed.
