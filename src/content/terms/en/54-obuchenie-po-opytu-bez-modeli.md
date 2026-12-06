---
title: "Learning from experience (model-free)"
group: "ocenivanie"
order: 150
short: "“Learning from what actually happened, without knowing the transition rules in advance.”"
confusion: "“With learning by a model: a model is when the rules are known; experience is when the environment answers and the transition table is unavailable.”"
where:
  - title: "Topic 05. Where we came from: there was a model on the right"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. Instead of a model — experience"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

Learning from experience (model-free) is a way of learning in which the agent (the one who makes
decisions) does not know the transition probabilities in advance (see
[Transition probability](/about/en/students/mai/rl/terms/35-veroyatnost-perehoda/)) and takes them
from what actually happened: instead of all possible outcomes you take the one step that was
played.

## How it differs from learning by a model

With an environment model ([Model of the environment](/about/en/students/mai/rl/terms/36-model-sredy/))
we substitute known probabilities into the formula and compute “what would happen if…”. Over
experience, the formula uses the single sampled outcome: the reward that arrived and the state we
ended up in. A model error is impossible here — but we also do not know the “would happen”.

## How it looks in our course

In Minesweeper 4 × 4 there are 1 965 960 true states: neither a transition matrix nor an
enumeration fits here. In tic-tac-toe there are only 19 683 positions, and the course even counted
them (5 478 reachable), but there is no model: the “transitions” of the environment are the
opponent’s moves, their probabilities are unknown and change while the opponent learns. So in both
tasks we learn from transitions ([Experience (a transition)](/about/en/students/mai/rl/terms/55-opyt-perehod/)):
the TD update corrects one cell based on the step that actually happened.

## Example

> The same step from S6 in two ways. With a model (it exists in topics 3–4): the rule 0.8 leads
> to S7, the slip 0.1 — to S2 and S10, and the formula honestly averages: −1 + 0.9·(0.8·v(S7) +
> 0.1·v(S2) + 0.1·v(S10)). Over experience — one dice roll was played: the slip carried the move
> down, the transition (S6, right, −1, S10) happened, and the formula takes only that: −1 +
> 0.9·v(S10). The agent might not have known the probabilities 0.8/0.1/0.1 at all — and would have
> known them wrongly. In Minesweeper that is exactly how it has to be: the probabilities of a mine
> are not given, yet the table cell is still corrected based on the step that happened. A model
> computes “what would be”, experience — “what happened”; one can learn from both, but only
> experience happens by itself.

## Common mistake

Thinking that “model-free” means “a bad method”. It is a trade-off: we lose the ability to compute
the expectation, and in return we get a working method in tasks where enumeration is impossible in
principle.
