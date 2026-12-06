---
title: "Layer"
group: "glubokoe"
order: 30
short: "Many neurons that look at the same inputs but with different weights — each catches its own pattern."
confusion: "With a “level of abstraction” in the general sense. A layer is a concrete set of neurons with shared inputs; the depth of a net is the number of such sets, not a “level of understanding”."
where:
  - title: "Session 8. Layer, perceptron, depth"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

A layer is a set of neurons that share the input but have their own weights. So each computes its own
combination and notices its own feature: one — that a piece stands in the cell, another — that the knight stands on
the edge. The output of a layer becomes the input of the next one ([Neuron](/about/en/students/mai/rl/terms/06-nejron/)).

## Why layers on top of each other

The first layer collects simple features, the second — their combinations, the third — combinations of combinations. So
the net does not “remember all combinations” but layers features on top of each other: for a board — “a piece in
the cell”, “the knight on the edge”, “the knight on the edge and under attack”.

## The two kinds of layers we have

- **convolution** (`conv`) — looks at a small window (3 × 3) and does it identically across the board: the same
  weights are applied to every cell, so knowledge is carried from cell to cell and fewer parameters are
  needed;
- **fully connected** (`fc`) — each neuron looks at all the inputs: it assembles the answer from the features.

Our net has two convolutional layers and two fully connected ones; 54 600 parameters. By layers: the 3 × 3
convolution from 14 channels to 16 — 2 032 parameters, the second one the same — 2 320, the fully connected layer 1 024 → 8 —
8 200, the output 8 → 4 672 — 42 048 ([Weights (net parameters)](/about/en/students/mai/rl/terms/08-vesa/)).
