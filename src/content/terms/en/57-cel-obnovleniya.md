---
title: "The update target"
group: "ocenivanie"
order: 180
short: "“The number the estimate is pulled towards in one step: for MC — the return, for TD — the reward plus the estimate further on.”"
confusion: "“With the TD error: the target is where we pull, the TD error is how far off we were.”"
where:
  - title: "Topic 05. Temporal differences: a target of two parts"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Topic 05. The learning step α: a share of the difference"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

The update target — the number the estimate is pulled towards in one step. The two methods have
different targets:

- **Monte-Carlo:** the target — the full return for the rest of the episode G;
- **temporal differences (TD):** the target — the reward for the step plus the discounted estimate
  of the next state: y = r + γ · max Q(s′, ·). (This is the Q-learning target. In SARSA, in place
  of the maximum — the value of the action the agent will actually take next in s′; see
  [SARSA](/about/en/students/mai/rl/terms/64-sarsa/).)

Term by term: G — the return, that is all the rewards until the end of the episode with the
discount γ applied (see [Return G](/about/en/students/mai/rl/terms/24-dohod-g/)); r — the reward
for the current step; γ — the discount factor, how strongly the future is discounted;
max Q(s′, ·) — the best of the action estimates in the next state s′.

## Why tell them apart

The difference determines when learning is possible at all. Monte-Carlo requires the end of the
episode: until the game is finished, there is no target. The TD target is available on every step —
the reward has already arrived, and we have the estimate of the next state.

## How it looks in our course

In the 3 × 4 maze a step costs −1, and the value of the exit is set to +10. So early in training
the target of an ordinary step equals −1.00 (the next cell is still estimated as zero), and the
target of a step into the exit — 8.00 = −1 + 0.9 · 10. Monte-Carlo learns such a target only after
the game is finished, while TD — right after the step. In chess a game is dozens of moves, waiting
for the end is expensive, and TD becomes the method of choice. In short episodic tasks (the maze,
tic-tac-toe) both work, and they are compared on the same numbers.

## Example

> The first step of training in the maze. The agent stands in S6, the table is still all zeros.
> The TD target: −1 + 0.9·0 = −1.00 — the neighbour is still “worth nothing”, but we already
> learn, from a single step. Monte-Carlo in the same situation is silent: there is no target until
> the game is finished; once it is, the target is the full return of the route, for example −1 −
> 0.9 − 0.81 + 0.9³·10 = 4.58 for a lucky one. A step into the exit is special: there is no next
> state, and the set value of the exit goes into the target: −1 + 0.9·10 = 8.00 — TD gives it
> instantly, MC — only at the end of the game. Hence the choice of method: long games (chess) —
> TD; short episodes (the maze, tic-tac-toe) — both are comparable.

## Common mistake

Mixing the target up with the TD error (see
[TD error](/about/en/students/mai/rl/terms/05-td-oshibka/)): the target is where we pull the
estimate, the error is how far off we were. And the second, mandatory one: a terminal transition
has no next state, so the target takes what the task sets for the exit, not the estimate of a
cell: in our maze it is +10, and the target of a step into the exit equals −1 + 0.9 · 10 = 8.00;
and in the variant where the reward for the outcome comes at the very end of the game (Minesweeper
and chess with a neural net), the target of such a step is simply the reward r (see
[[link|Terminal state]]). Otherwise we would substitute the estimate of a position that no longer
exists.
