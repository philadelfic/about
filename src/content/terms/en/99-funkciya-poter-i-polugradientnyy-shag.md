---
title: "The loss function and the semi-gradient step"
group: "glubokoe"
order: 70
short: "\"The squared error between the estimate and the target: the net shifts its weights along it.\""
confusion: "\"With the TD error: the error is the difference, loss is the square of the difference averaged over the batch.\""
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. The loss curve and the jump at 3 020"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The loss function (loss) is the number we want to decrease. For a net it is the squared error between the current estimate and the target:

$$
L(\theta) = \bigl(y - Q_\theta(s,a)\bigr)^2, \qquad \theta \leftarrow \theta - \alpha \nabla_\theta L
$$

Read term by term. `Q_θ(s, a)` is the estimate of the net for the state `s` and the action `a` (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)); `θ` is the weights of the net; `L` is the error itself, squared; `α` is the size of the step; `∇_θ L` is the gradient, that is, the direction in which the error grows fastest. The second part of the formula is the step itself: the weights shift against the gradient, that is, towards a smaller error.

The target `y` is the number the estimate is pulled towards: the reward `r` for the current move plus the best estimate of the next position `s′`, taken with the weight γ (the discount, see [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)); more — on the page [The target of the update](/about/en/students/mai/rl/terms/57-cel-obnovleniya/). If the game is over, the target position does not exist, and the target is simply the reward `r`. The target `y` is at the same time counted **a constant**: it is not differentiated through. That is why the step is called semi-gradient — the gradient is taken only over the current estimate, not over the target.

## Why “semi-gradient”

If we differentiated over the target as well, the step would also take into account how the target itself changes when the weights shift. That is another, dearer problem; in TD learning the target is fixed on purpose — that way the step stays a simple rule of shifting weights, not a second problem for two.

## How it looks in our course

The size of the step is set by the optimiser Adam — 10⁻⁴ (see [The optimiser (Adam)](/about/en/students/mai/rl/terms/102-optimizator-adam/)), the batch is 64 transitions (see [Batch](/about/en/students/mai/rl/terms/100-batch/)). In the log the averaging window is the last 200 values of loss. The loss curve was analysed at the session: the window minimum 0.0150 at game 3 020, the maximum 15.4072 at 9 220, by the ten-thousandth a fall to 8.3146. One plot already shows that training goes unevenly; the cause of the jump is unknown — a coincidence with the joint of two training sessions is not yet a proof.

Separately: loss is what the net learns, not how well it plays. What grows may be not the error in the estimate but the scale of the Q estimates themselves.

## Example

> One step of training in numbers. The agent moved and received r = −0.005 (the penalty per move); the target net promises on the next position the best answer 0.40, so the target is y = −0.005 + 0.99·0.40 = 0.391. The net being trained now says 0.35. The TD error δ = 0.391 − 0.35 = 0.041; loss = δ² = 0.0017. The gradient is taken only over the net: the number 0.391 is fixed before the step and is not differentiated through. The step moves the weights so that Q(s, a) grows towards 0.391 — against the gradient, towards a smaller error. And if this move ended the game with a loss (r = −1), there is no second term at all: y = −1, and the estimate must be pulled towards −1.

## A common mistake

Confusing loss with the TD error (see [TD error](/about/en/students/mai/rl/terms/05-td-oshibka/)): the error is the difference, loss is the square of the difference averaged over the batch. And second: letting the gradient through the target — for example, not freezing the target net when computing it (in PyTorch forgetting `.detach()` on the target), — then the target stops being a constant, and training drifts away: the step no longer decreases the error.
