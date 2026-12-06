---
title: "The Markov property"
group: "osnovy"
order: 270
short: "“The future depends only on the current state, not on how we got into it.”"
confusion: "“With full observability: the Markov property is about the sufficiency of the state, not about everything being visible.”"
where:
  - title: "Topic 03. The Markov property"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Session 7. The state — what is seen, and what is not in it"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
---

## What it is

The Markov property — a requirement on the environment: the future depends only on the current
state, not on how we got into it.

$$
P(s_{t+1} \mid s_t, a_t, s_{t-1}, a_{t-1}, \dots) = P(s_{t+1} \mid s_t, a_t)
$$

Read term by term: s_t — the current state, a_t — the action made from it, s_{t+1} — the next
state, t — the number of the step. On the left — the probability of ending up in s_{t+1} if the
whole history is known (what happened before this step and which actions preceded it), on the
right — if only the current state and action are known. The property holds when these two
probabilities are equal. The same is true for the reward: in the MDP of the course a transition is
written as p(s′, r | s, a) — and the reward too is determined only by the current state and action.

If the property holds, the state is a sufficient summary: the history can be forgotten and the
counting continued. If not, the history cannot be unknown, and the table “state → estimate”
averages incompatible continuations.

## How it looks in our course

- **Tic-tac-toe:** the state — the 3 × 3 board, and it determines everything that follows. The
  environment is Markov.
- **Minesweeper 4 × 4:** the picture of the board does not determine the future — different mine
  arrangements stand behind it (there are 120 on a 4 × 4 field), and the same picture allows
  different outcomes. For the agent, Minesweeper is not Markov.
- **Chess:** the future is determined by the full position, but the history of moves and en passant
  are deliberately not put into the state of the course — the net does not know how we got here, so
  for this net the environment is not quite Markov (a simplification of the course, not a property
  of chess).

## Example

> Numbers instead of words: in the maze, knowing only cell S6, the future is known exactly — right
> 0.8 to S7, 0.1 to S2, 0.1 to S10, and how we got to S6 (from above, from below, from far away)
> does not matter. Now remove one piece of knowledge from the state — for example, “is there a
> mine here or not” (as in Minesweeper): the same cell with the same picture gives both a win and a
> mine — the history/the hidden part of the world became necessary, and the property broke. Markov-
ness is checked by exactly this question: “knowing the current state, can I predict the next step
without the history?”

## Common mistake

Mixing the Markov property up with full observability. The Markov property — about the sufficiency
of the state for prediction; observability — about whether the agent sees this state in full. In
Minesweeper it is the first that is violated: what the agent sees does not determine the future.
