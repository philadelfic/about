---
title: "SARSA"
group: "ocenivanie"
order: 260
short: "“A TD method that evaluates both the policy and the action: the target — r + γ · Q(s′, a′) with the same noise.”"
confusion: "“With Q-learning: in SARSA the same ε-greedy policy chooses the next action, in Q-learning — the maximum over all actions.”"
where:
  - title: "Topic 05. A single policy: we learn about our own"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. Our ε-noise enters the target"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 11. One transition — two targets"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
---

## What it is

SARSA — a TD method (training over temporal differences, see
[The TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)) with a single policy: it
evaluates the same policy the agent acts with. The difference from
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/) is in the target: not the maximum
over all actions is taken, but the estimate of the action the policy has **already chosen** in the
next state.

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\bigl[\, r + \gamma \cdot Q(s', a') - Q(s,a) \,\bigr]
$$

Notation: s — the state, a — the action, r — the reward for the step, s′ — the state after the
step, a′ — the action chosen by the policy in s′, γ — the discount factor, α — the share of the
difference taken per step (see
[α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)).

The name of the method is a glue of five letters: s, a, r, s′, a′ (State, Action, Reward, State,
Action). One cell is corrected — the pair (s, a) whose step has just happened; a′ is not an object
of training but a part of the target.

## Why

It is honest: exactly what the agent will actually do lands in the target, together with all the
randomness of the ε-greedy rule (ε — the share of steps given to chance). Hence the possible price:
in an environment where a random move costs dearly, SARSA may choose more cautiously — it knows in
advance that sometimes it will choose a worse move. This is a testable hypothesis for a concrete
setting, not a property of the method (see
[Caution of SARSA](/about/en/students/mai/rl/terms/127-ostorozhnost-sarsa/)).

## The numbers of the session

The “cliff” variant (the course’s own environment: the bottom row S9–S11 ends in a fall, a step
from the edge costs −100), cell S10 after 100 episodes: the action estimates — up −0.35, down
−24.66, left 0.13, right 5.46, the mean over the four −4.86. With r = −1, α = 0.1, γ = 0.9,
ε = 0.1, in nine cases out of ten SARSA will continue greedily — to the right, and the target
equals −1 + 0.9 · 5.46 = 3.91. In the remaining cases the move is random: ε = 0.1 is split over
four actions, so “down” comes up once in forty — and then the target sinks: −1 + 0.9 · (−24.66) =
−23.19. On average over many steps the SARSA target equals −1 + 0.9 · (0.9 · 5.46 + 0.1 · (−4.86))
= 2.99 — 0.93 less than the maximum would have taken.

## Example

> The 3 × 4 maze, γ = 0.9, ε = 0.1. The agent in S6 greedily stepped right and ended up in S7.
> Then the same ε-greedy policy plays: most often it will choose “right” again, and the SARSA
> target for Q(S6, right) = −1 + 0.9 · 6.2 = 4.58; if, however, a random move down to S10 came up
> in S7, the target = −1 + 0.9 · 3.12 = 1.81. SARSA takes into the target the action that actually
> happened — so it “knows” the price of a random move in advance; in an environment where such a
> move is expensive, this may make it more cautious than Q-learning, which in the same transition
> looks only at the maximum.

## Common mistake

Thinking that SARSA and Q-learning are the same thing with different letters. The difference is
exactly a′: in SARSA the estimate of the chosen action stands in the target, in Q-learning — the
maximum over all.
