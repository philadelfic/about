---
title: "MDP"
group: "osnovy"
order: 240
short: "“A task of four things: states, actions, transition probabilities and the discount γ.”"
confusion: "“With a ‘simulator’: an MDP is the description of the task (the mathematics), a simulator is the code that plays it out.”"
where:
  - title: "Topic 03. What an MDP is"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Session 2. The four things of an MDP — in words and in lines of the file"
    href: "/en/students/mai/rl/seminars/02-iz-lekcij-v-kod/"
---

## What it is

A Markov decision process (MDP) — the description of the task in full, from which no part can be
dropped:

- the set of states **S** — all the positions the agent can end up in;
- the set of actions **A** — all the moves it can make;
- the transition probabilities **p(s′, r | s, a)** — how the environment answers a move and how
  much it pays for it: s — the state we move from, a — the action, s′ — the state we ended up in,
  r — the reward;
- the discount factor **γ** — the weight of the future rewards (see
  [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)).

The reward is not a separate item of the list: it sits inside the transition probabilities — where
the answer to the question “where will we end up and how much will we get” lives.

## Why it is needed

The MDP is the common language of the course. (In session 8 the same set is written as ⟨S, A, P, R,
γ⟩ — with the reward as a separate element; the difference is in the notation, not in the task.) A
task described by four things yields to the Bellman equations (see
[The Bellman equation](/about/en/students/mai/rl/terms/43-uravnenie-bellmana/)), iterative
evaluation and Q-learning (see
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)). A task described by the words “I
want the agent to play well” yields to no method: we just try something and do not understand what
exactly we are optimising.

## How it looks in our course

The 3 × 4 maze is already an MDP: twelve cells, four actions, the probabilities 0.8 / 0.1 / 0.1
and γ = 0.9. The taxi park is also an MDP: the state — the district and the time of day, the
action — which district to drive to look for an order, and the same γ = 0.9, because today’s order
is worth more than an order in an hour.

## Example

> An everyday one: a navigator. The state — where the car is and where the traffic jams are; the
> actions — turns at the intersections; the transition probabilities — the rules of the road and
> the character of the traffic (“with probability 0.8 I will make it in 5 minutes, with 0.2 — I am
> standing”); γ — how important it is to arrive in twenty minutes rather than skip this
> intersection beautifully. Throw out any of the four elements — the task stops being stated:
> without states there is nothing to describe the world with, without γ there is nothing to
> explain why one route is “better” than another.

## Common mistake

Mixing the MDP up with a simulator: an MDP is the mathematical description of the task, a
simulator is the code that plays it out. And the second mistake — appending the reward as the
fifth item without understanding why: in the notation of this course it is not there, it is part of
the transition probabilities. The notation of session 8 with a separate R — the same task, just
folded differently; you can choose either form, but you must know where the reward is in it.
