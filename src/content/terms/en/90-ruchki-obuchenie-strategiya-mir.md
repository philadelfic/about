---
title: "Knobs: learning, strategy, world"
group: "strategii"
order: 30
short: "\"One letter — different meanings: α and ε exist for learning and for the strategy, σ — for the world.\""
confusion: "\"With the “knobs of a strategy”: there the letters of one strategy, here all the letters of the course and whose they are.\""
where:
  - title: "Session 5. The knobs of the strategies"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. The letters out loud"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Topic 05. Three knobs: α, γ, ε"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

In the course the same letters mean different things in the two halves of the course: in the topics and at the seminars. α and ε exist both in a topic (learning) and at a seminar (strategy), and σ is not a knob of the agent at all but a property of the world. The table is needed so that, having taken a letter from a neighbouring problem, you do not bring its meaning here.

| Letter | Where it applies | What it means | Our value |
|---|---|---|---|
| α | learning: the learning step (topic 05, see [α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)); at session 6 — the “rate of forgetting” | the share of the difference between the new reward and the old estimate that we take into the estimate | 0.1 |
| ε | strategy: the share of random probes (topics 02 and 05, sessions 3–6); in DQN — a schedule (see [The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/)) | how often the agent picks at random | 0.1 |
| γ | learning: the discount (see [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)) | the weight of future rewards: the further the reward, the smaller its contribution | 0.9; in the bandit there is no γ — there is no episode |
| c | strategy: the UCB bonus (see [UCB](/about/en/students/mai/rl/terms/82-ucb/)) | the price of the unfamiliar | 2.0 |
| η | strategy: the pace of the preferences in the gradient policy (see [The gradient policy](/about/en/students/mai/rl/terms/83-gradientnaya-strategiya/)) | how much one result redraws the probabilities | 0.1 |
| σ | world: the drift of the averages (see [The drift of the averages](/about/en/students/mai/rl/terms/87-dreyf-srednih/)) | how much the average of a dish wanders per day | 0.05 / 0.05 / 0.01 / 0.20 over four groups of dishes |
| Q₀ | strategy: optimistic initialisation (see [Optimistic initialisation](/about/en/students/mai/rl/terms/81-optimistichnaya-inicializaciya/)) | the value the inflated estimates start from; 5 is above the ceiling of the reward | 5 |

## Why α sounds differently

In topic 05 α is the share of the difference we take into the estimate. At session 6 the same letter is called the “rate of forgetting”: yesterday's estimate of a dish was 1.0, today's reward is 1.4; at α = 0.1 the estimate becomes 1.0 + 0.1 × 0.4 = 1.04 — it barely moved, at α = 0.9 it will be 1.0 + 0.9 × 0.4 = 1.36 — it jumped to today's result. It is the same quantity, just said in words about memory.

## What never happens

σ is not a knob of the agent: it is a property of the world, the “nervousness of the kitchen”. At σ = 0.05 over twenty days the best dish can drift away by about 0.2. And γ is not needed in the bandit: the reward arrives at once for the lunch, there is no episode, nothing to discount — so there is no γ in the code, and that is honest.

## Example

> One Tuesday in the cafe “where to have lunch” — and two owners of the numbers at once. The world (the letter σ): the cutlet had an average of 1.20, the kitchen drifts: μ ← 1.20 + 0.05·noise → it became 1.24. That is σ, a property of the kitchen: the student cannot influence it. The agent (the letter α): the student remembered the cutlet at 1.10, today got 1.30 — the estimate became 1.10 + 0.1 × (1.30 − 1.10) = 1.12. That is α, the knob of the agent's memory. And there is no γ here at all: the reward arrived at once for the lunch, there was no episode, nothing to discount. The result of the day: σ moved the world (1.20 → 1.24), α moved the estimate (1.10 → 1.12) — these are not the same setting, and they have to be turned in different places: σ in the world flag, α in the strategy config.

## A common mistake

Taking a letter from a neighbouring problem: α = 0.9 in a topic about learning is “forget instantly”, not “learn fast”. And the second mistake is tuning σ as a knob of the strategy: σ changes the world, not the behaviour of the agent.
