---
title: "Non-linearity (relu)"
group: "glubokoe"
order: 20
short: "\"Replace the negative with zero: without it a net of linear layers stays linear.\""
confusion: "\"With “yet another layer”: relu is not a layer but a threshold rule inside a neuron: it has no weights and remembers nothing.\""
where:
  - title: "Session 8. A neuron: weighted sum and threshold"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

A non-linearity is a rule that stands inside a neuron and makes the net non-linear. Ours is `relu`: “replace the negative with zero”. A neuron sums its inputs with its weights and the bias, and if the sum is negative it stays silent and gives out 0; if positive — it gives out the sum itself.

The formula of the neuron: `h = relu(Wx + b)`. Here `x` is the numbers at the input, `W` is the weights (a weight for every input), `b` is the bias, `h` is the answer of the neuron. The whole sum passes through `relu` as a whole: only the total signal can turn out negative, not a separate input.

## Why it is needed

Without it a stack of linear layers stays a linear function: however many layers you stack, the net still computes one linear transform of the input. The non-linearity allows building complex dependencies. That is the meaning of depth: relu is not a decoration but the reason why adding layers really adds something.

## How it looks in our course

In our chess net relu stands in the hidden layers — after each convolution and after the first fully connected one; on the output layer there is none: the estimates must be able to be negative (a loss of −1, a penalty per move of −0.005), and relu cuts off everything below zero (see [A neuron](/about/en/students/mai/rl/terms/06-nejron/) and [A layer](/about/en/students/mai/rl/terms/07-sloj/)). The whole net is 54 600 parameters (see [Weights (the parameters of a net)](/about/en/students/mai/rl/terms/08-vesa/)), and there are about 10⁴⁷ positions in chess: a table will not hold that many, while the net works with any board. More about the border between a table and a net — on the page [When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).

## Example

> A neuron with three inputs: x = (2, −1, 4), weights w = (0.1; 0.5; −0.2), bias b = 0.3. The sum: 2·0.1 + (−1)·0.5 + 4·(−0.2) + 0.3 = −0.8 — negative, relu gives 0, the neuron stays silent. We raise the bias to 1.3: the sum is 0.2 — relu passes it as is, the answer is 0.2. In the chess net that is how features “light up”: a neuron tuned to “a knight on the edge” stays silent until the total signal becomes positive. And the output layer has no relu for the same reason, seen from the other side: if the negative were replaced with zero there, the net would never say “this move is worse than zero” — and a bad move must receive an estimate below zero.

## A common mistake

Taking relu for “yet another layer”: it is not a layer but a threshold rule inside a neuron — one number comes out, not a new set of numbers. And second: forgetting the slope at zero. For relu the slope is zero on the left, one on the right, and at zero itself the derivative is undefined — there it is simply defined by hand: in PyTorch it is 0, somewhere 0.5 is taken; an exact zero almost never happens, so the choice hardly influences training.
