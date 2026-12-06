---
title: "Self-supervised learning"
group: "tipy"
order: 40
short: "\"The answer is built from the data itself: a masked word, the next frame, a neighbouring node of a graph.\""
confusion: "\"With unsupervised learning: there is no labelling there at all, while here it exists — simply derived from the data, not given by a human.\""
---

## What it is

Self-supervised learning is learning where the data itself serves as the teacher. The text is covered and asked to be restored, the frame — to predict the next one, the node of a graph — to guess the neighbours. A “correct answer” from outside is not needed: it is computed from the same thing that is fed to the input, by a mechanical rule. The difference from unsupervised learning: there there is no target at all and structure is sought; here the target is formulated and derived from the data.

## How it looks here

There is no pure self-supervised learning in the course. The closest thing one can call similar is the target of the TD update: in DQN the target y = r + γ · max Q(s′) is also derived from data, but not from the same data — it comes from the future position, not from a distorted input. The difference is visible on chess: in pure self-supervised learning the net predicts a move that has already happened, while in DQN — a value that nobody knows yet.

## Example

> Let us record 376 431 pairs “position — move” from session 8 — these are played games, and there is not a single manual mark in them. Take a position, hide the move the agent made in it and ask the net to guess it. The answer lies in the same data, it was simply covered — the record itself serves as the teacher. The error is counted as usual, and the weights move against the gradient. Note the subtlety: the net learns to predict the moves that have already happened, not the moves that were the best — nobody recorded the “best move”.

## A common mistake

To confuse self-supervised learning with unsupervised learning: there there is neither a labelling nor a target — structure is sought; here the target exists, simply derived from the data. The second mistake — “in RL there is no teacher either, so this is self-supervised learning”: no. In RL the target comes from the reward for an action that has not happened yet — that is a signal of the environment, not data.
