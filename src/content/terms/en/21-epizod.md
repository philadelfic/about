---
title: "Episode"
group: "osnovy"
order: 140
short: "\"One interaction from the start to the terminal state: in saper — one game.\""
confusion: "\"With a game of chess: the game ends by the rules of the game, the episode — by the rules of the environment.\""
where:
  - title: "Topic 02. Trajectory, episode, terminal state"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
  - title: "Topic 03. The episodic task"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
---

## What it is

An episode is one run of the agent from the initial state to the end, and the end is set by the environment. In saper it is a game, in the maze 3 × 4 — a walk from S1 to the exit S12. Inside the episode steps go on, each with its own reward, and at the end — [[link|Terminal state]] and the end of the record.

## What it is for

The episode is the unit of experience: exactly the transitions of one episode are fed to training. And only in an episodic task does γ = 1 make sense. γ is the discount factor, it devalues future rewards (see [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)). When the end of the episode is guaranteed, the sum of rewards is finite and the estimates converge, and the horizon — the distance the agent looks ahead — does not run away.

## How it looks here

In saper 4 × 4 the game is short — no more than fourteen moves — and γ = 1 is honest here: there is an end, there is nothing to discount. In the maze the episode at seed = 7 (see [Seed and the window of seeds](/about/en/students/mai/rl/terms/112-sid-seed-i-okno-sidov/)): S1 → S2 → S3 → S4 → S8 → S12, five steps, the return 3.12.

## Example

> In saper 4 × 4 an episode is a game: 16 cells closed, two mines, so no more than fourteen moves, and the end is guaranteed — either +1 or −1. Since the end is inevitable, the sum of rewards is finite, and γ = 1 is honest there: there is nothing to discount. In the maze the episode is a walk from S1 to S12: five steps, the return 3.12; as soon as the environment returned done, the record of the trajectory is closed, and new steps do not get into it. The next episode starts from a clean S1.

## A frequent mistake

To confuse an episode with a game of chess: the game ends by the rules of the game, the episode — by the rules of the environment. For a human a chess game ends in mate or a draw, but in our chess environment games are not played out to mate: the environment itself cuts the episode off.
