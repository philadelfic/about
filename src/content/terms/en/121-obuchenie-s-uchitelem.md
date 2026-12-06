---
title: "Supervised learning"
group: "tipy"
order: 10
short: "\"There is a labelling: for every example the correct answer is known, and the model learns to produce it.\""
confusion: "\"With reinforcement learning: there the correct answer does not exist — there is a reward for what the agent did.\""
where:
  - title: "Topic 01. The three paradigms of learning"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
  - title: "Session 8. One line instead of a table"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

Supervised learning is when the correct answer is known in advance for every example, and the model learns to produce that answer. The features go in, the label comes out: for an ad — the price of the flat, for a photo — the breed of the dog, for a pair “state — action” — the value estimate. Learning comes down to something simple: take a loss function and reduce it on a labelled sample.

The main word here is “in advance”. The answer is known before the training, it does not depend on what the model did, and it does not need to be mined by trials.

## How it looks here

There is no pure supervised learning in the course: all the tasks are about consequences. But almost-supervised learning exists, and it is at the very core of DQN. The net receives a position and produces the estimates of the actions, and at training a target is substituted for it — the reward plus the best estimate of the next position, taken with the weight γ. The error is counted as the square of the difference: (y − Q_θ(s,a))². This is exactly the scheme of supervised learning: there is an input, there is a target, there is a loss function.

The difference is one, but the main one: the teacher here is not a human and not a labelled row, but the estimate that the net itself built ([The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)). The check is simple: if the “correct answer” can be named in advance, without observing the consequences — that is a teacher; if it appears only after the action is made — that is already not a teacher.

## Example

> Chess, session 8: the net receives a board of 8 × 8 (64 cells, 14 channels) and produces estimates for 4 672 actions — one for each. At training for one action a target is substituted: the reward +1 for a win, −1 for a loss, 0 for an ordinary move and −0.005 per move; to these, the estimate of the next position is added with the weight γ. The net predicted 0.42, the target turned out 0.50: the error (0.08)² = 0.0064, it is averaged over the 64 transitions of the batch, and the weights shift against the gradient. The loss curve over a hundred games: the minimum 0.0150 at game 3 020, the maximum 15.4072 at game 9 220. It is visible that the “correct answer” for the net does not exist in advance: it is assembled anew every time from the reward and the estimate.

## A common mistake

To confuse the teacher with a live human who checks the works. The teacher is the one who knows the answer: a label, a sensor, a rule, an accumulated estimate. The second mistake — to decide that “since there is a reward, this is supervised learning”: the reward comes after the action and is not the correct answer to the input. The third — to decide that there is no labelling, so this is unsupervised learning: no, RL has a signal, it just comes from the consequences, not from the structure of the data.
