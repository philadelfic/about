---
title: "Semi-supervised learning"
group: "tipy"
order: 30
short: "\"There is a labelling only for part of the examples: for the rest the structure of the data itself works.\""
confusion: "\"With self-supervised learning: there the answer is built from the data by a rule, here part of the answers is real — just not for everybody.\""
---

## What it is

Semi-supervised learning is when only part of the sample is labelled, and the rest is raw data. There is a teacher, but not for all: on the labelled part the model learns, and the unlabelled part shows how “normal” data looks — from it pseudolabels (confident predictions of the model) and a consistency check appear. Then the model labels part of the data itself, and the labelled sample grows without new people.

## How it looks here

There is no such setting in the course — and this must be said directly, not inventing an example. The closest thing that occurs nearby is exploration in RL: for the agent part of the environment is already explored and covered by an estimate, and part is not yet. But the mechanism is different: the unexplored in RL is closed by the reward from the environment, while in semi-supervised learning the label is put by the model itself — from the data it has seen.

## Example

> 10 000 games of saper 4 × 4. 500 are labelled: in which moves the agent uncovered a mine and in which it did not. On these 500 the model learns to predict mines — and applies it to the remaining 9 500, which have no marks. The confident predictions (say, 300 games where the picture is unambiguous) become a pseudolabel, and the next round of training rests already on 800 examples instead of 500. Nobody labelled the second hundred by hand — it grew out of the first.

## A common mistake

To confuse semi-supervised learning with “little data, but all of it is labelled”. Semi-supervised learning is the opposite: there is much data, and only part is labelled. The second mistake — to take a pseudolabel for a label: it is a guess of the model, and if the model makes a mistake, the mistake multiplies over the whole sample.
