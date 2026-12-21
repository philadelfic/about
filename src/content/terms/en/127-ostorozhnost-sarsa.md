---
title: "Caution of SARSA"
group: "ocenivanie"
order: 275
short: "A hypothesis: if a random action costs dearly, SARSA may choose more cautiously. It is tested with a number — the share of steps with an executed repositioning."
confusion: "With the law “SARSA is always more cautious than Q-learning”: this is a hypothesis for a concrete environment, not a property of the method."
where:
  - title: "Session 11. Caution of SARSA — a hypothesis, not a law"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
  - title: "Session 11. A hypothesis or a conclusion"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
---

## What it is

Caution of SARSA is a testable hypothesis: if a random exploratory action in the environment costs
dearly, accounting for the actually chosen next action may lead
[SARSA](/about/en/students/mai/rl/terms/64-sarsa/) to a more cautious choice than
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/). More cautious means choosing
expensive actions less often.

Why it may be so. In SARSA the target holds the value of action a′, which the agent actually chose
in the next state — together with all the randomness of the ε-greedy rule. If the random step is
expensive, its value lands in the target and underestimates the estimate of the previous action. In
Q-learning the target holds the maximum over the table, therefore the target does not see the price
of a random step.

## Why it is a hypothesis, not a law

Only one thing follows from the formulas: the SARSA target is not higher than the Q-learning target
on the same transition (see [The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)).
What this leads to in the learned policy is a question of experiment: in another environment, under
another ε and another price of error the result may be different. Therefore the hypothesis is
formulated for a concrete setting and tested with a number.

It is tested with behaviour, not with income alone: by the share of steps with an executed
repositioning separately by phases of the day in the ordinary and penalty scenes. It is counted on
evaluation runs (see [Evaluation run](/about/en/students/mai/rl/terms/128-ocenochnyy-progon/)).

## Example

> The car fleet from lab 3: 13 actions, 12 of them repositionings, and an executed repositioning costs
> 3 points. A random action of the ε-greedy policy therefore most often turns out to be a
> repositioning and costs money. The hypothesis of the assignment: “the more expensive the mistake,
> the fewer cars SARSA repositions compared with Q-learning”. “A more expensive mistake” is the
> transition from the ordinary scene to the penalty one, where a missed order in a working phase
> costs −5 points. The number to test it — the share of steps with an executed repositioning by
> phases of the day at the points `sarsa` and `q`, and then at `sarsa_penalty` and `q_penalty`.

## A common mistake

To say “SARSA is more cautious than Q-learning” as an established fact. Without numbers and without
conditions this is a hypothesis; it becomes a conclusion only together with the number, the scene,
ε and the number of runs (see [Conclusion with a number](/about/en/students/mai/rl/terms/131-vyvod-s-chislom/)).
