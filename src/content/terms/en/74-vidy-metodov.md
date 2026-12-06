---
title: "Kinds of methods: from Monte-Carlo to DQN"
group: "ocenivanie"
order: 360
short: "“A map of methods: what stands to the right of the plus in the update target.”"
confusion: "“With ‘methods in general’: the map shows how the methods differ in the target, not in the implementation.”"
where:
  - title: "Topic 05. Temporal differences: a target of two parts"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. Two characters on one environment"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 7. Two policies, one line"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

All the methods of the course differ in one detail: what stands to the right of the plus in the
update target (see [The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)). The
target answers the question “what do we pull the estimate towards”, and how we store and update it
— is a consequence. Why understand this: by this one detail it is visible which method is more
cautious and which is bolder.

| Method | Update target | When available | What we pay |
|---|---|---|---|
| Monte-Carlo | G — the return for the rest of the episode | only at the end of the episode | slow, but the target is honest |
| SARSA | r + γ · Q(s′, a′) — the estimate of the action the policy will choose itself | on every step | exploration noise lands in the target |
| Q-learning | r + γ · max Q(s′, ·) — the estimate of the best continuation | on every step | the target is “not ours”, but steady |
| Value iteration | max in the Bellman equation | over a model of the environment | an environment model is needed |
| DQN | like Q-learning, but a net gives the estimate | on every step | three pillars instead of a table |

Notation: G — the return for the rest of the episode (see
[Return G](/about/en/students/mai/rl/terms/24-dohod-g/)), r — the reward for the step, γ — the
discount for the future (see
[Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)), s′ — the state we ended
up in, a′ — the action the policy will choose there, Q(s′, a′) — the estimate of that action (see
[Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)), max Q(s′, ·) — the best
of the estimates of all actions in the next state.

Two clarifications to the table. Value iteration (see
[Value iteration](/about/en/students/mai/rl/terms/48-iteraciya-po-cennostyam/)) takes in the
Bellman equation the maximum over all actions instead of the policy weight and requires a model of
the environment (see
[Model of the environment](/about/en/students/mai/rl/terms/36-model-sredy/)): the transition rules
must be known in advance. DQN ([DQN](/about/en/students/mai/rl/terms/97-dqn/)) has a net instead of
a table, and it pays for that with three pillars: the experience buffer, the target net and the ε
schedule ([Experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/),
[Target net](/about/en/students/mai/rl/terms/09-celevaya-set/),
[The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/)).

## The numbers of the session

One environment, two methods (topic 05 of the course, “Two characters on one environment”): the
estimate error — how far the table is from the optimal one — for SARSA 8.00 → 2.85, for Q-learning
8.01 → 1.69; correct greedy actions — 7 of 11 for SARSA, 4 of 11 for Q-learning. One table, two
policies (session 7): pairs in the table — 110 558 for SARSA, 64 923 for Q-learning. In the maze
variant “cliff” (the bottom row S9–S11, a step down from it costs −100) there are 59 falls for
SARSA and 96 for Q-learning — with the base α = 0.1.

## How to read the table

The main axis is one: what stands to the right of the plus. SARSA (see
[SARSA](/about/en/students/mai/rl/terms/64-sarsa/)) substitutes Q(s′, a′), Q-learning (see
[Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/)) — max Q(s′, ·). Everything else
(noise in the target, speed, steadiness) follows from this difference.

## Example

> One transition (S6, right, −1, S7), γ = 0.9, the neighbours’ estimates: S7 = 6.2. Four methods —
> one difference, to the right of the plus: Monte-Carlo — there is no target yet, the game is not
> over, we wait until the end. SARSA — −1 + 0.9 · Q(S7, the policy’s move) = 4.58, if the policy
> chose “right” again. Q-learning — −1 + 0.9 · max Q(S7, ·) = 4.58 regardless of what the agent
> did. Value iteration — over a model of the environment: 0.8 · 4.40 + 0.1 · 4.40 + 0.1 · 1.70 =
> 4.13. DQN — like Q-learning, only the “table” is computed by a net. The whole map of methods —
> in one transition.

## Common mistake

Thinking that SARSA and Q-learning are the same thing with different letters: the difference is
exactly one sign in the target, but it changes everything — both the return and the number of
falls. And the second mistake — choosing a method by its name instead of by what is more expensive
in the task: in a task with a cliff, catastrophes cost more than a small difference in return.
