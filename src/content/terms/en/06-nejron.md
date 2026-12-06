---
title: "Neuron"
group: "glubokoe"
order: 10
short: "Computes the weighted sum of the inputs, adds the bias and passes the result through a non-linearity."
confusion: "With a “brain” and with a “black box”. A neuron is a function with numbers: `relu(Σ wᵢxᵢ + b)`, and we can enumerate all its parameters."
where:
  - title: "Session 8. Extra: what a neural network is"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

A neuron is the simplest computational cell of a net. It receives numbers (inputs), multiplies each by its
weight, sums them, adds the bias and passes the sum through a non-linearity:

```
a = relu(Σ wᵢxᵢ + b)
```

Term by term: `xᵢ` — the i-th input, that is a number; `wᵢ` — its weight, how strongly this input pulls the answer
up or down; `b` — the bias, the shift from zero; `Σ` — the sum over all inputs at once. `relu` is
“replace the negative with zero”: if the total signal is negative, the neuron stays silent and gives out 0,
if positive — it answers with it ([The non-linearity (relu)](/about/en/students/mai/rl/terms/96-nelineynost-relu/)).

## Why a non-linearity

Without it several layers in a row would give the same as one layer: the composition of linear
transforms is again a linear transform. `relu` is not decoration but the reason why depth
adds anything.

## Where it is in the course

In chess one neuron is one cell inside a layer: it looks at its piece of the input (in a convolution —
at a 3 × 3 window of the board) and answers with a number. The weights of all the neurons together are the “memory” of the net: in
the chess net of the course there are 54 600 of them, and before training they are random ([Weights (net parameters)](/about/en/students/mai/rl/terms/08-vesa/),
[Layer](/about/en/students/mai/rl/terms/07-sloj/)).
