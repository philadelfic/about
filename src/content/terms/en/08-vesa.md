---
title: "Weights (net parameters)"
group: "glubokoe"
order: 40
short: "The numbers in the matrices of a net — what training picks; everything learnt lies in them."
confusion: "With “examples” and with “data”. Examples are the experience the net has seen; the weights are what remained of that experience. That is why one saves not the examples but the weights."
where:
  - title: "Session 8. Weights are the memory"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. Saving what is trained"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. The net: knowledge is the weights"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

Weights are the numbers that the net keeps and that training picks. In a neuron each input is multiplied
by its own weight; in a layer such numbers lie in a matrix. The whole “memory” of a net is the set of its weights: our
chess net has 54 600 of them. Before training they are random, after — picked so that the estimates are
closer to the truth.

## How they are picked

A forward pass (the net gives out an estimate) → an error (how far the estimate is from the target) → a gradient step
(the weights move towards a smaller error) → repeat. In DQN the target is taken as a constant, so the step
is called semi-gradient ([DQN](/about/en/students/mai/rl/terms/97-dqn/), [The loss function and the semi-gradient step](/about/en/students/mai/rl/terms/99-funkciya-poter-i-polugradientnyy-shag/)). The weights are moved by the
optimiser: in the course it is Adam with step 10⁻⁴ ([The optimiser (Adam)](/about/en/students/mai/rl/terms/102-optimizator-adam/)).

## Why it matters for saving

“To save a trained net” = to save the weights. The memory of a table is records, of a net — weights; in both cases
it is data, so `pickle` for the table and `torch.save` for the weights are one and the same principle:
trained → saved → loaded → play. The checkpoint file at 10 000 games weighs 886 217 bytes —
less than a megabyte ([Checkpoint](/about/en/students/mai/rl/terms/103-chekpoint/)).
