---
title: "Interaction step"
group: "osnovy"
order: 120
short: "\"One circle: state → action → reward → new state.\""
confusion: "\"With an episode: a step is a unit of time, an episode is the whole series of steps to the end.\""
where:
  - title: "Topic 02. One step in time"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 02. The agent cycle and the environment"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
---

## What it is

One beat of work: the agent picks an action, the environment answers with a new state and a number — the reward. In the notation it is the transition

$$
s_t \to a_t \to r_{t+1},\ s_{t+1}
$$

Read term by term: s_t — the state at moment t, a_t — the action picked at that moment, r_{t+1} — the reward for that action, s_{t+1} — the state after the step. The index of the reward is shifted by one not out of habit: the reward comes after the action, so it belongs to the next moment of time.

## What it is for

The step is the unit of counting in the course. From this comes the order of the computations in the code: the reward belongs to the transition, not to the action. Mix up the indices — you will get a wrong return, and the mistake is not seen at once.

## How it looks here

In the code a step is the call `step(action)`: the environment returns the observation (what the agent sees), the reward and the end flag (`done`). In the maze 3 × 4 there are twelve cells, S1 — the start, S12 — the exit: a step costs −1, and entering the exit gives +10 and ends the episode; the route from S1 to the exit is five steps. In saper there are no more than fourteen moves in a game.

## Example

> The route from S1 in the maze 3 × 4 step by step, with the indices from the formula:
>
> | t | s_t | a_t | r_{t+1} | s_{t+1} | done |
> |---|---|---|---|---|---|
> | 0 | S1 | right | −1 | S2 | 0 |
> | 1 | S2 | right | −1 | S3 | 0 |
> | 2 | S3 | right | −1 | S4 | 0 |
> | 3 | S4 | down | −1 | S8 | 0 |
> | 4 | S8 | down | +10 | S12 | 1 |
>
> The reward lives in the row of the step that brought it, and its index is one more than that of the action: in the code one cannot assign r before the call of step(). Five steps — and the return 3.12 (see Return G).

## A frequent mistake

To confuse a step with an episode: a step is a unit of time, an episode is the whole series of steps to the end, see [Episode](/about/en/students/mai/rl/terms/21-epizod/). The second — to forget about the shift of the reward index.
