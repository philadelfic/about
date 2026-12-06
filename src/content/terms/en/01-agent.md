---
title: "Agent"
group: "osnovy"
order: 60
short: "The one who makes decisions: sees the state, picks an action and receives a reward."
confusion: "With an agent “program” in general. An agent in RL is the rule for picking an action (the policy) plus what it uses: a table or a net. The code that prints the board is not an agent."
where:
  - title: "Topic 02. Agent and environment"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Session 1. Agent and environment"
    href: "/en/students/mai/rl/seminars/01-agent-i-sreda/"
---

## What it is

The agent is the one who makes decisions. It looks at what it sees (the observation), picks an action,
and the environment gives back a new observation and a number — the reward. Everything the agent “can do” is its
policy: the rule by which an observation turns into an action (it is also called the strategy,
[Strategy (policy)](/about/en/students/mai/rl/terms/27-strategiya-politika/)).

## What it consists of

- **The policy** — the rule of choice: take the action with the best estimate, or with probability ε take
  a random one. ε is the share of random probes; in saper ε = 0.1, that is every tenth move is a guess
  ([The ε-greedy strategy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)).
- **Memory** — where what is learnt is kept: the table `Q(s, a)` in saper (it is an estimate of the pair “state,
  action”: how much reward awaits the agent if it makes action a from state s —
  [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/), [Value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/)) or the weights of the net in chess —
  54 600 numbers ([Weights (net parameters)](/about/en/students/mai/rl/terms/08-vesa/)).
- **The learning rule** — how the memory changes after a step: the TD update ([TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)).

The environment is not part of this. The environment is the second side: it holds the state, checks the actions and gives out
the reward ([Environment](/about/en/students/mai/rl/terms/02-sreda/), [Reward](/about/en/students/mai/rl/terms/23-voznagrazhdenie/)). That is why the same environment can serve both a
tabular agent and a net one: only the memory and the rule of choice change.

## Where it is in the course

The first session is entirely about this: agent and environment, a step, a reward, an episode ([Episode](/about/en/students/mai/rl/terms/21-epizod/)). The numbers of the course:
in saper 4 × 4 with two mines the agent gets +1 for a win, −1 for a mine and 0 for an ordinary cell; in chess,
out of 4 672 possible moves in the starting position twenty are legal. The agent has one role: to pick an action
from the observation.
