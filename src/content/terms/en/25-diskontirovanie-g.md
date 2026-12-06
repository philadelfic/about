---
title: "Discounting (γ)"
group: "osnovy"
order: 180
short: "\"The weight of the future rewards: γ sets how far ahead the agent is ready to look.\""
confusion: "\"With a “discount for haste”: γ does not speed up or slow down, it decides whether the future is counted at all.\""
where:
  - title: "Topic 02. Return and discounting"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 03. Discounting: why the future has a weight"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

Discounting is the rule by which the future rewards enter the estimate with a weight. γ is the discount factor, a number from 0 to 1: the bigger γ, the further ahead the agent looks.

$$
G_t = r_{t+1} + \gamma r_{t+2} + \gamma^2 r_{t+3} + \dots
$$

Read term by term: r_{t+1} — the nearest reward, its weight 1; r_{t+2} — the next one, weight γ; r_{t+3} — further still, weight γ². At γ = 1 all the future rewards are counted fully, at γ = 0 — only the nearest one.

## Why

Without the discount the sum of the rewards in a continuing task (see [Episodic and continuing tasks](/about/en/students/mai/rl/terms/39-epizodicheskaya-i-nepreryvnaya-zadacha/)) diverges: the value becomes infinite, and no estimate converges. In an episodic task, where there is an end, γ = 1 is admissible.

## The numbers of the session

In the maze γ = 0.9, a step costs −1, the exit gives +10. From this the return of the optimal route from S1: four steps of −1 with the weights 1, 0.9, 0.81 and 0.729 and the exit with +10 under the weight 0.9⁴ = 0.6561 (five steps to the exit, hence the fourth power): −1 − 0.9 − 0.81 − 0.729 + 0.6561 · 10 = 3.12. A smaller γ would cut the contribution of the distant rewards, a bigger one would draw more noise from the long tail into the estimate. How far ahead the agent looks at such a γ — [The horizon 1/(1−γ)](/about/en/students/mai/rl/terms/26-gorizont-1-1g/).

## Example

> The same pair of rewards — a step of −1 and the exit +10 — at different γ: γ = 0: −1 (only the current step is seen); γ = 0.5: −1 − 0.5 + 0.25·10 = 1.00; γ = 0.9: −1 − 0.9 + 0.81·10 = 6.20; γ = 1: −1 − 1 + 10 = 8.00. The bigger γ, the weightier the +10 at the end — the further the agent is ready to go for it. In the maze of the course γ = 0.9 and five steps from S1 to the exit: the return 3.12 — and the value map becomes the more generous to a cell, the closer it is to the exit.

## A frequent mistake

To think of γ as a “discount for haste”: it does not speed up or slow down, it decides whether the future is counted at all. And γ = 1 in a continuing task is not “just a setting” but a mistake after which the task does not compute.
