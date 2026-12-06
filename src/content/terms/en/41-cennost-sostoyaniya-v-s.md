---
title: "State value V(s)"
group: "ocenivanie"
order: 10
short: "“How much it is worth on average to end up in this state and keep playing by the policy.”"
confusion: "“With the value of an action Q: V — how much the state is worth, Q — how much a concrete move from it is worth.”"
where:
  - title: "Topic 03. The value of a state"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 04. Policy evaluation"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

The state value V(s) — one number per state: how much the agent (the one who makes decisions) will
get on average if it starts in state s and further acts by policy π. The policy π is the rule of
choosing actions; the index π in the notation means that the value also depends on which rule is
being played.

## How it is computed

Not by enumeration but iteratively: the Bellman equation ties V(s) to the values of the next
states, and the Bellman operator rewrites the whole table anew in one pass. Details — on the pages
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/) and
[Iterative evaluation](/about/en/students/mai/rl/terms/47-iterativnoe-ocenivanie/).

## How it differs from Q

Q — the value of an action: V answers “how good is the position”, Q — “how good is this concrete
move from this position”. A move cannot be chosen by V: it is exactly Q that is needed, because the
decision is made over an action. In the flesh: in S6 under the “always right” rule V = −3.21 — and
from this number you cannot see that the best move from there is down. The map of all the
quantities — on the page
[Kinds of estimates: V, Q and the optimum](/about/en/students/mai/rl/terms/73-vidy-ocenok/).

## How it looks in our course

In the 3 × 4 maze this is the table of state values: for every cell one number showing how much it
is worth to be here and further go by the policy. For the “always right” rule in the cell marked
S6 it is −3.21. In tic-tac-toe in lab 1 exactly this quantity is stored: V(s) — the estimate of the
win probability for the one who moves.

## Example

> Take the bottom row of the maze under the “always right” rule (γ = 0.9, a step −1, slips
> 0.8/0.1/0.1). All three cells play the same action — right, while the values are different:
> V(S9) = +1.50, V(S10) = +3.76, V(S11) = +6.54. The number grows as you approach the exit — that
> is exactly “how much it is worth to be in the cell and keep playing by the rule”. Note: one
> action — three prices, because the value belongs to the cell, not to the move. And the other way
> round: in S6 stands V = −3.21, and from this one number you cannot in any way understand where to
> go — the best move from there (down) is only learned over q.

## Common mistake

Considering V the “price of a position in chess” that can be named right away. It is not intuition
and not a heuristic: V is computed from the rules of the environment and the policy, and only later
coincides with the human estimate of the strength of a position.
