---
title: "Five signs of an RL task"
group: "osnovy"
order: 20
short: "\"Five checks by which one can see that the task is exactly for reinforcement learning.\""
confusion: "\"With our “Reinforcement learning” page: there — what it is, here — how to tell an RL task from the others.\""
where:
  - title: "Session 1. Five signs: worth trying if…"
    href: "/en/students/mai/rl/seminars/01-agent-i-sreda/"
  - title: "Session 1. How reinforcement learning differs"
    href: "/en/students/mai/rl/seminars/01-agent-i-sreda/"
---

## What it is

Five checks by which one can see that the task is exactly for reinforcement learning (RL), not a prediction of a number and not an exact calculation. RL is when a system (it is called the agent) acts in an environment and learns from the reward for its actions; if the task is solved by a formula or reduces to predicting a number, RL is not needed here.

There are five checks, not three: at the midterm test No. 1 (a written test on lecture 2 and the first session) one is asked to name any three of the five, so it is worth remembering the full list.

## The five signs

1. **The task is solved step by step.** Not “find one answer” but making decisions in sequence. An example — a scored game: move by move.
2. **The action influences what happens next.** Today's choice changes tomorrow's options: in chess a move that leads to mate in ten moves differs from a greedy capture of a pawn now. Greedy is the name for a move that takes the gain immediately and does not think about what comes after.
3. **The reward comes not at once but after several steps.** The signal is delayed: for a correct move they sometimes pay only at the end of the game.
4. **The rule of actions is unknown or too complex.** What is unknown is exactly the strategy — how to play — not the rules of the game: the rules of the moves in chess are known, but there is no winning strategy.
5. **One can interact with the environment.** There is a simulator or a safe way to try. Without this training cannot be started, no matter how suitable the rest of the list looks.

These are the same distinctions of reinforcement learning from ordinary learning, only from the other side: there is no ready correct answer, the agent collects the data itself, the reward is delayed, and a mistake costs time and money. More — on the page [Reinforcement learning](/about/en/students/mai/rl/terms/11-obuchenie-s-podkrepleniem/).

## A check on four tasks

The timetable of classes — no: it is solved by exact methods, and there decisions are not made step by step. A scored game — yes: decisions step by step, the reward is delayed, safe trials exist. A churn forecast from history — no: it is a prediction, not a decision, see [A prediction is not a decision](/about/en/students/mai/rl/terms/13-prognoz-ne-reshenie/). The temperature in a data centre — yes: continuous control step by step and safe trials.

## Example

> The temperature in a server hall — let us check all five signs. Every minute the agent chooses the cooling power: 0, 1 or 2. The reward per minute is −0.01 · (T − 22)², where T is the temperature; overheating to +30 °C costs a one-off −10. First sign: a decision every minute, step by step — yes. Second: today's power changes the temperature in half an hour, that is tomorrow's options — yes. Third: the consequences of the decision show up in tens of minutes, the reward is delayed — yes. Fourth: there is no formula for ideal cooling with a changing flow of machines — yes. Fifth: there is a simulator of the hall, nothing can be broken — yes. All five — a task for RL. The timetable of classes, for comparison: solved by exact calculation, no steps — RL is not needed.

## A frequent mistake

To think that there are three signs and to name only “steps, influence on the future, delayed reward”. The full list is the five points above, and for any three of the five the midterm test gives full marks. The second mistake — to confuse the fourth sign with “the environment is unknown”: what is unknown is not how the world is built but how to act in it.
