---
title: "Optimiser (Adam)"
group: "glubokoe"
order: 100
short: "\"The rule by which the net shifts the weights against the gradient: ours is Adam with a step of 10⁻⁴.\""
confusion: "\"With α of tabular learning: α is a share of the difference in the estimate, the optimiser is the rule for shifting the weights.\""
where:
  - title: "Session 8. Saving what is trained: the table goes into a file"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The optimiser is the rule by which the net shifts the weights (see [Weights (the parameters of a net)](/about/en/students/mai/rl/terms/08-vesa/)) towards a smaller error. Ours is Adam with a step of 10⁻⁴: in one step the weights change just a little.

## Why it is needed

The gradient (see [The loss function and the semi-gradient step](/about/en/students/mai/rl/terms/99-funkciya-poter-i-polugradientnyy-shag/)) says in which direction the error grows fastest — one must move the opposite way; the optimiser decides how long a step to make and how to compute it, so that training does not jump back and forth and does not freeze. Adam has its own memory — two moving averages for each weight: the mean gradient m (it forgets the past at the rate β₁ = 0.9) and the mean square of the gradient v (β₂ = 0.999). At the start both are almost zero, so they are divided by a correction — the bias correction: m̂ = m/(1 − β₁ᵗ), v̂ = v/(1 − β₂ᵗ), where t is the step number. The step: the weights are shifted by α·m̂/(√v̂ + 10⁻⁸) — every weight has its own amount.

## How it looks here

Adam with a step of 10⁻⁴. The state of the optimiser — its accumulated memory of the recent steps — goes into the checkpoint (see [Checkpoint](/about/en/students/mai/rl/terms/103-chekpoint/)): otherwise training cannot be continued from the same place — the weights would be the same, the memory of the optimiser would not, and training would continue from the wrong point.

## Example

> The first steps of Adam with a constant gradient g = 1.0. After the first step the memory is: m = 0.1·1.0 = 0.1; v = 0.001·1.0² = 0.001. If Adam did not fix the “cold start”, the step would be α·m/√v = 10⁻⁴ · 0.1/0.0316 ≈ 3.16·α — three times bigger than needed, and with a small gradient the distortion is even worse. The bias correction fixes this exactly: m̂ = 0.1/(1 − 0.9) = 1.0; v̂ = 0.001/(1 − 0.999) = 1.0; the step = α·m̂/(√v̂ + 10⁻⁸) = exactly 10⁻⁴ = α. That is why Adam has no “ramp-up” in the first steps. The second practical conclusion is the same as in the term about the checkpoint: every weight has its own accumulated memory (m and v), and without it further training starts “with an empty memory” — the weights are the same, the steps are not.

## A common mistake

To confuse the optimiser with α of tabular learning (see [α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)): there α is the share of the difference between the new target and the old estimate that gets into the estimate; in a net α is the size of the step by which the weights are shifted. And the second one: save the weights but not the state of the optimiser — then training continues, but not from the same place.
