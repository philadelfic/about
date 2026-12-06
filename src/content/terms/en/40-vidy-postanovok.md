---
title: "Kinds of problem settings: from a bandit to DQN"
group: "osnovy"
order: 330
short: "“A map of settings: a bandit, an MDP, an episodic and a continuing task, a POMDP, DQN.”"
confusion: "“With ‘kinds of policies’: the map is about problem settings, not about rules of choice.”"
where:
  - title: "Session 3. The bandit: how a step is built"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Topic 03. What an MDP is"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Session 8. When a table, when a net"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The course goes from simple settings to complex ones, and on every step exactly one new thing is
added.

| Setting | What there is | What there is not | Example |
|---|---|---|---|
| One-armed bandit | one lever (a choice variant), reward right away | no choice | a slot machine |
| Multi-armed bandit | several levers, reward right away | no states or transitions | an A/B test, drug doses |
| MDP | states, actions, transition probabilities, γ | — | the 3 × 4 maze, the taxi park |
| Episodic task | the task has an end | — | a game of chess, tic-tac-toe |
| Continuing task | no end | γ = 1 is not allowed | the climate in a building, a data centre |
| POMDP | the observation is incomplete | the state does not determine the future | Minesweeper 4 × 4 |
| MDP with approximation (DQN) | the same MDP, but the agent’s memory is a neural net | a table — does not scale | chess |

DQN is reinforcement learning where a neural net replaces the table of estimates (see
[DQN](/about/en/students/mai/rl/terms/97-dqn/)); only that is added, the MDP setting itself stays
the same.

## Why a bandit is not yet an MDP

A bandit has neither states nor transitions: chose a lever, got the reward, forgot. There is
nothing to plan, so a bandit is about learning on payoffs, not about chains of decisions. The
transition from a bandit to an MDP is adding the state and the fact that an action changes the
future.

## The numbers of the session

Minesweeper 4 × 4: 64 923 pairs in the table after a hundred thousand games of training.
Tic-tac-toe: 5 478 positions, 765 after symmetries. Chess: of the order of 10⁴⁷ positions and 0.7 %
of repeats — there is nothing to memorise. The chess net: 54 600 parameters — that many weights for
any position: the input is always 8 × 8 × 14, the output is always 4 672.

## Example

> The whole ladder of settings on one everyday line — pizza delivery. One oven with an unclear
> output — a one-armed bandit: no choice, only estimation. Three bakeries to choose from — a
> multi-armed bandit: lever A/B/C with their own means, no state. A courier around a district,
> where it matters where he is now and what the orders are — an MDP. A shift until the end of the
> working day — an episodic task (there is an end, γ = 1 is allowed). A dispatch office that works
> without an end — continuing (γ < 1 is mandatory). An order at an address in the fog, when the
> whole picture is not visible — a POMDP. And when there are so many districts that a table does
> not fit, — a net replaces the table, and that is DQN: the setting is the same, the memory is
> different.

## Common mistake

Thinking that “an MDP is always a table”. An MDP is the description of the task, and a table or a
net is the way to solve it. And the second mistake — mixing up an episodic and a continuing task:
chess is episodic for a human, while in our chess environment the episode is cut off by the
environment itself (an advantage of more than five pieces or fifty half-moves without a capture) —
there γ = 1 would be allowed, but the course took 0.99.
