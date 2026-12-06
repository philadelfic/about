---
title: "Transition probability"
group: "osnovy"
order: 280
short: "“P(next state | current, action): the rule by which the world answers a move.”"
confusion: "“With the action probability π(a|s): one is the rule of the environment, the other — the rule of the agent.”"
where:
  - title: "Topic 03. The transition probability p(s′, r | s, a)"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 03. An example in numbers: the 3 × 4 maze"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

The transition probability — the rule by which the environment answers an action:

$$
p(s', r \mid s, a)
$$

It is the probability of getting reward r and ending up in state s′ after action a was made from
state s; the vertical bar reads as “given that”. Together with the sets of states and actions and
the discount factor γ this is the formal description of the task — the
[MDP](/about/en/students/mai/rl/terms/31-mdp/).

## How it looks in our course

The 3 × 4 maze: from cell S6 the action “right” with probability 0.8 leads to S7, with probability
0.1 slips up into S2, with probability 0.1 — down into S10. The sum of the probabilities over the
outcomes equals one — this is checked in every row. The same meaning in Minesweeper: before the
first click all 16 cells are closed, and each can be a mine with probability 2/16 = 0.125 — that is
also a transition, only without a choice of direction.

## Why it is needed

Knowing the transition probabilities, one can compute the value of a state without making a single
step in the environment. But only if the model is known — see
[Model of the environment](/about/en/students/mai/rl/terms/36-model-sredy/). If there are no
transition rules — we learn over experience, and then the probabilities gradually show up in the
estimates.

## Example

> The second example, with the numbers of session 7. Minesweeper 4 × 4, two mines: there are 120
> arrangements of mines in total (two cells out of sixteen). Arrangements where a concrete cell is
> a mine — 15 (it is occupied, the second mine is any of the remaining fifteen). So the first click
> on any cell is a transition with the probability of a mine 15/120 = 0.125: with it the reward −1
> and the end of the game, with the other 0.875 — the number on the cell and the continuation. The
> rule is the same for all cells, the probabilities sum to 1 — that is p(s′, r | s, a) before any
> policy.

## Common mistake

Mixing the probabilities of the environment up with the probabilities of the policy. The first —
the rule of the world: p(s′, r | s, a). The second — the rule of the agent: π(a|s), the probability
with which the policy chooses action a in state s. Both quantities participate in one step, and
they are regularly confused.
