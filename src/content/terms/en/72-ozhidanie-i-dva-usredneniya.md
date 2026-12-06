---
title: "Expectation and two averagings"
group: "ocenivanie"
order: 340
short: "“The mean over the outcomes of the environment and the mean over the actions of the policy — two different averagings.”"
confusion: "“With ‘mathematical expectation in general’: here it matters that there are two averagings and they must not be mixed up.”"
where:
  - title: "Topic 03. How the value of a state and the value of an action are connected"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. The rakes"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

The mathematical expectation — the mean value of a random quantity: we take all the possible
outcomes and average over their probabilities. In the Bellman equation (see
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/)) there are two such
averagings at once, and they must not be mixed up.

For the state V — the price of a cell (see
[State value V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)):

$$
v_\pi(s) = \sum_a \pi(a|s)\, \sum_{s', r} p(s', r \mid s, a)\, [\, r + \gamma v_\pi(s') \,]
$$

For the action Q — the price of a move (see
[Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)):

$$
q_\pi(s,a) = \sum_{s', r} p(s', r \mid s, a)\, [\, r + \gamma v_\pi(s') \,]
$$

Notation: s — the state (the cell), a — the action (the move), s′ — the state we ended up in, r —
the reward for the step, γ — the discount for the future (see
[Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)), π(a|s) — the
probability of choosing action a in state s (see
[Policy](/about/en/students/mai/rl/terms/27-strategiya-politika/)), p(s′, r | s, a) — the
probability of getting reward r and ending up in s′ after move a from s.

The two averagings are:

- **averaging over the environment** — over the outcomes of an action: where we end up and how
  much we get for it (the weights p(s′, r | s, a));
- **averaging over the policy** — over the actions the policy chooses (the weights π(a|s)).

In the equation for V both averagings stand side by side: first we enumerate the moves, then the
outcomes of each move. In the equation for Q only the first remains: the action is already chosen,
and there is nothing to average over it.

## Why they must not be mixed

The outer summation — over the actions of the policy, the inner one — over the outcomes of the
environment. Swapping them gives a different quantity with a different meaning, and the numbers
stop converging to the correct ones.

## Example

In the 3 × 4 maze, from cell S6 the action “right” leads with probability 0.8 to S7, with
probability 0.1 slips up into S2 and with probability 0.1 — down into S10. Averaging over the
environment averages these three outcomes with the weights 0.8 / 0.1 / 0.1. Averaging over the
policy is the mean over four actions with the weights π(a|s): with an ε-greedy policy (see
[ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)) about nine tenths of
the weight goes to the action “right”, and the remaining 0.1 of the probability mass is split
between the other three actions.

> The 3 × 4 maze, cell S6, slips 0.8/0.1/0.1, γ = 0.9, the neighbours’ estimates: 6 (S7), 6 (S2),
> 3 (S10). Averaging over the environment — computing q(S6, right): 0.8 · (−1 + 0.9 · 6) + 0.1 ·
> (−1 + 0.9 · 6) + 0.1 · (−1 + 0.9 · 3) = 0.8 · 4.40 + 0.1 · 4.40 + 0.1 · 1.70 = 4.13. Averaging
> over the policy — computing v(S6): the same q of the four moves but with the weights π(a|s): the
> greedy move gets the main share of the weight, three random ones — the ε remainder. Swapping the
> averagings is impossible: you get a different number with a different meaning.

## Common mistake

Thinking that “the mathematical expectation is always the mean over all outcomes”. In
reinforcement learning there are two of them: over the outcomes of the environment and over the
actions of the policy. And the second mistake — forgetting that the policy enters the equation for
the state but does not enter the equation for the action.
