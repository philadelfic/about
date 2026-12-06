---
title: "Deterministic and stochastic policies"
group: "osnovy"
order: 210
short: "“One always gives the same response, or a choice with probabilities — how exactly the policy takes the action.”"
confusion: "“With a deterministic and a stochastic environment: determinism of the environment is a property of the world, of the policy — a property of the agent.”"
where:
  - title: "Topic 02. The policy — the rule of choosing actions"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 03. The value of an action and the probability of choice"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

A policy — the rule of choosing an action (more detail —
[Policy](/about/en/students/mai/rl/terms/27-strategiya-politika/)). Over this rule there are two
kinds:

- **deterministic** — in a state the same action is always chosen;
- **stochastic** — actions are chosen with probabilities, and the policy stores a probability
  distribution.

The formula of the policy — the probability of choice: π(a|s) — “with what probability, in state
s, to choose action a”. In a deterministic policy one of the probabilities equals 1, the rest are
zero.

## Why tell them apart

It determines where the randomness comes from. If the policy is deterministic, all the randomness
is in the responses of the environment. If it is stochastic, there is randomness in the choice of
the agent too, and it lands in the estimate the agent learns over (that is how SARSA works — an
algorithm that evaluates a move over the same policy it plays with itself, see
[SARSA](/about/en/students/mai/rl/terms/64-sarsa/)).

## How it looks in our course

The ε-greedy policy is stochastic by construction: with probability ε — a random action (ε — the
share of steps given to chance), otherwise — the best known. In tic-tac-toe the policy chooses a
move over the value table, and when estimates are equal takes the first cell 0–8 in order —
otherwise the routes of two identical agents would diverge. (The same role as the convention “go
right” in the maze.)

## Example

> One cell S6, the policy deterministic: “right”. In a maze without slips the outcome is always
> the same: S7. The same agent in an environment with slips: 0.8 → S7, 0.1 → S2, 0.1 → S10. The
> policy did not change — it is deterministic in both cases; the different outcomes came from the
> environment. The policy became stochastic only if the probabilities themselves appeared in its
> row: up 0 · left 0 · right 0.8 · down 0.2. The determinism of the policy is a property of the
> agent, the determinism of the environment — a property of the world; they are independent.

## Common mistake

Mixing a deterministic and a stochastic environment up with the policy. The determinism of the
environment is a property of the world (the transition rules), the determinism of the policy — a
property of the agent. Chess is deterministic as an environment, but the policy in it can still be
random.
