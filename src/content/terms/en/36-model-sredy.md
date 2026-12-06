---
title: "Model of the environment"
group: "osnovy"
order: 290
short: "“Knowing the transitions in advance: the value can be computed without entering the environment. But it is also possible without a model — to learn over experience.”"
confusion: "“With a ‘model’ as a neural net: a model of the environment is about the rules of the world, a model of the agent — about its estimates.”"
where:
  - title: "Topic 03. The transition probability p(s′, r | s, a)"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 05. Where we came from: there was a model on the right"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

A model of the environment — knowing the transition rules in advance: for every pair “state,
action” it is known where the agent will end up and with what probability, and how much it gets for
that.

## What it gives

With a model the value can be computed without entering the environment: substitute the
probabilities into the Bellman equation (see
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/)) and get the
estimate of every move right away. Without a model, learning over experience remains — by the fact
of what actually happened (see
[Learning from experience (model-free)](/about/en/students/mai/rl/terms/54-obuchenie-po-opytu-bez-modeli/)).

## How it looks in our course

The maze — a full model: 12 cells, four actions, the probabilities 0.8 / 0.1 / 0.1, γ = 0.9, the
reward −1 per step and +10 for the exit. On such a model they first teach the method with a model,
and then — over experience, and compare.

## Example

> What a model gives, in one number: q(S6, right) = −1 + 0.9 · 6.20 = 4.58 — we took the
> probability of the outcome and the value of the cell from the transition rules and computed the
> estimate of the move without making a single step in the environment. Without a model that is
> impossible: first the step, then the number. An everyday one: a metro map with a schedule — a
> model of transport, you count the transfers at home; without the map you learn on the rides —
> longer, but more honest over your own experience. The course goes both roads on the same maze
> and compares.

## Common mistake

Mixing three things up: the model of the environment (the description of the rules), the simulator
(the code that plays these rules out) and the model of the agent (its estimates — for example, a
net). The model of the environment is about the world, not about the agent.
