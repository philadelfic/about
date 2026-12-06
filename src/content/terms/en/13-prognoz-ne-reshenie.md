---
title: "A prediction is not a decision"
group: "osnovy"
order: 30
short: "\"A prediction answers the question “what will happen”, a decision — the question “what to do”.\""
confusion: "\"With a predictive model: it answers “how much will there be”, not “what to do, and who answers for it”.\""
where:
  - title: "Session 1. A prediction is not a decision"
    href: "/en/students/mai/rl/seminars/01-agent-i-sreda/"
  - title: "Topic 01. When RL is really needed"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

A prediction answers the question “what will happen?” — the price, the churn, the demand. A decision answers the question “what to do?” — whom to deliver the order to, what to include in the release. Reinforcement learning deals only with decisions: it picks actions, it does not predict numbers.

## Example: customer churn

**A prediction.** The model looks at the history and answers the question “how many will leave”. It is a number, and the model answers for its accuracy.

**A decision.** “What to do if they leave”: whom to call as the leader, whom to give a discount, whom not to touch. It is a sequence of decisions, each with consequences. Here the result is answered for not by the model but by the one who makes the decision and takes it upon themselves.

The difference is seen on one step: the prediction “the client will leave” changes nothing in the world, while the decision “call the leader” changes it.

## Why they must not be mixed

A prediction from history is [Supervised and unsupervised learning](/about/en/students/mai/rl/terms/14-obuchenie-s-uchitelem-i-bez-uchitelya/): there are examples with a correct answer, and one has to learn to produce it. A decision is [Reinforcement learning](/about/en/students/mai/rl/terms/11-obuchenie-s-podkrepleniem/): there is no correct answer, there is a [Reward](/about/en/students/mai/rl/terms/23-voznagrazhdenie/) for the result, and the agent collects the data itself. A churn prediction from history is exactly the first case: there are no step-by-step decisions, and experimenting is impossible — the clients cannot be remade.

In the course the same distinction is seen in numbers: in saper 4 × 4 the agent does not predict where the mine is — it chooses a cell and at the end of the game gets +1 for a win or −1 for a mine, and it is judged by the share of wins: after a hundred thousand games play without random probes — greedy, that is always the move with the best estimate — gives 96.8 %.

## Example

> A prediction: “out of a hundred clients with such a history about 80 will leave in a month”. It is a number, and the model answers for its accuracy. A decision: whether to call these hundred clients, if a call costs 300 ₽, a discount gives 5 %, and the yearly profit per client is 12 000 ₽. The prediction does not change the world: the clients will leave as they would have. The call changes it: someone will stay, and the history for the next predictions will become different. The model will not answer whom to call: calling all hundred — 30 000 ₽ of expenses, calling the ten with a leaving probability ≥ 0.9 — 3 000 ₽. Who eventually stayed — that is the metric of the one who decides, not of the model.

## A frequent mistake

To think that a good prediction already solves the task. “The clients will leave” says nothing about what to do, and even more — about how many clients would have left after the call. A decision has another metric: how many clients stayed.
