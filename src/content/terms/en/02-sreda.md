---
title: "Environment"
group: "osnovy"
order: 80
short: "What the agent interacts with: holds the state, takes in an action and returns a reward."
confusion: "With the “window of a program” and with “the world in general”. A window with a board knows no rules — it is not an environment. The environment is the part of the code that answers for the transitions and the reward; in our pack it is env.py."
where:
  - title: "Topic 02. Agent and environment"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Session 8. The MDP of chess: four pieces from env.py"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The environment is the second side of the interaction: the world in which the agent acts. It has three duties:
to know the current state, to check whether the action is legal, and to return the result of a step: a new observation,
a reward and the end-of-episode flag (an episode is one game from start to finish, [Episode](/about/en/students/mai/rl/terms/21-epizod/)).

## The contract of a step

A “contract” is an agreement between the environment and the agent: which functions the environment must have. In code there are
usually four:

- `reset()` — start a new episode and return the first observation;
- `step(action)` — make a step: return `(observation, reward, done)`, where `done` is 1 if the episode
  has ended, and 0 otherwise;
- `legal_actions()` — which actions are admissible at all in this state ([The mask of legal moves](/about/en/students/mai/rl/terms/18-maska-legalnyh-hodov/));
- `render()` — show the state to a human (for debugging, it has nothing to do with learning).

The numbers of the course: in saper 4 × 4 with two mines the environment gives a reward of +1 for a win, −1 for a mine and 0 for
an ordinary cell; in chess the environment has 4 672 possible actions, of which in the starting position
twenty are legal.

## Where it is in the code: frameworks

Frameworks for reinforcement learning keep one and the same environment contract: `reset()` — start a game,
`step(action)` — make a step and return `(observation, reward, done)`. We already have such a contract:
it is `environment.py` from session 2 and `env.py` from lab 1. So code written for
Gymnasium usually ports to ours almost without edits — the implementation of the environment changes, and the calls
`reset` and `step` stay the same.

**Gymnasium** — the reference interface of an environment; **Stable-Baselines3** — ready-made algorithms on top of
Gymnasium; **CleanRL** — one file per algorithm; **RLlib** — a large set of algorithms.
In the course we write the environment and the agent ourselves, but their contract is exactly the same.

## What the environment is not

The environment does not keep what is learnt and does not pick actions — that is the agent's business. And the environment does not have to be a window:
the board may not know the rules at all, if the rules live on the server and the window only shows the field
(that is how the duel bridge from session 8 is built). The question “is this an environment?” is decided not by the looks but by who
returns the reward and `done`.
