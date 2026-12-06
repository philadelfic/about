---
title: "Reinforcement learning in the general picture"
group: "tipy"
order: 50
short: "\"Five types of learning differ in what is given: an answer, structure, part of the answer, data or a reward for an action.\""
confusion: "\"With supervised learning: even when the net learns on a target net, that is not a teacher — the target depends on the future, not on a ready answer.\""
where:
  - title: "Topic 01. The three paradigms of learning"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

Five types of learning differ in what is given to the model at the input:

| Type | What is given | What it learns |
|---|---|---|
| Supervised | Labelled examples with answers | To reproduce the correct answer |
| Unsupervised | Data without labelling | To find structure: groups, anomalies |
| Semi-supervised | Part of the examples is labelled, part is not | To learn on the labelled part, to label the rest itself |
| Self-supervised | Only data | The answer is derived from the data by a rule |
| Reinforcement | An environment, actions, reward | To choose the actions that maximise the total reward |

Reinforcement learning is the only one where the “correct answer” is not given and is not derived from the data: it is produced by the consequences. Hence three consequences that distinguish RL from the rest: there is no labelling; the agent collects the data itself; one has to answer for the whole sequence of decisions, not for a separate move ([Reinforcement learning](/about/en/students/mai/rl/terms/11-obuchenie-s-podkrepleniem/), [Five signs of an RL task](/about/en/students/mai/rl/terms/12-pyat-priznakov-rl/)).

## How it looks here

The course is entirely about RL, therefore here RL is not “one more item in the list” but what the other four are built around. In topic 01 they are gathered into one table ([The three paradigms of learning](/about/en/students/mai/rl/topics/01-oblast-primenimosti/)) — here each type is taken apart separately: [supervised](/about/en/students/mai/rl/terms/121-obuchenie-s-uchitelem/), [unsupervised](/about/en/students/mai/rl/terms/122-obuchenie-bez-uchitelya/), [semi-supervised](/about/en/students/mai/rl/terms/123-poluobuchenie-s-uchitelem/), [self-supervised](/about/en/students/mai/rl/terms/124-samoobuchenie/).

## Example

> One and the same sample — 1 000 games of saper 4 × 4 — and five different tasks on it. Predict a win by the number of the first moves: there are answers (won or lost) — supervised learning. Sort the games by style — “aggressive”, “careful” — without a single mark: unsupervised learning. Label 100 games by hand, leave the remaining 900 empty: semi-supervised learning. Hide the move the agent made and ask to guess it: the answer lies in the data itself — self-supervised learning. And finally: choose a move so as to win — a correct move does not exist, the mines are new every time, and there is only +1 at the end of the game and −1 for a mine. That is RL: after 100 000 such games the agent wins 96.8 % (a random player — 0.5 %), but not a single correct move was ever shown to it.

## A common mistake

The main mistake — “RL is supervised learning where the reward became the label”. No: the label does not depend on the action in advance, and the price of a mistake comes after the action is made — and one has to answer for the whole sequence, not for a separate move. The second mistake — “no labelling, so this is unsupervised learning”: RL has a signal, it just comes from the environment, not from the structure of the data. The third — to forget about the intermediate types: semi-supervised and self-supervised learning stand between “a teacher” and “RL”, and they are confused most often.
