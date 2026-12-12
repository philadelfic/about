---
number: 10
title: "The car fleet: from a task description to an MDP"
summary: "A webinar without code: the dispatcher's task for a fleet of 5 cars and 4 stations turns into an MDP card. The manual step gives 7; lab 3 starts."
date: "08.12.2026 · 11.12.2026"
covered:
  - "Formulated the dispatcher's task: what the algorithm sees, what it decides and by which number we will know the policy got better"
  - "Laid out the scene: four stations, five cars, thirteen actions, a step of one hour"
  - "Took the transition apart as an action plus two sources of randomness — demand and sickness"
  - "Introduced the environment contract in the Gymnasium style: your own class with reset() and step(), without importing the library"
  - "Walked one hour by hand through the five points of the step order and got reward 7"
  - "Assembled the MDP card over six slots: S, A, p, R, γ and the metric"
  - "Justified the continuing formulation: there is no terminal, the sum of rewards without discounting diverges"
  - "Separated the reward per step from the metric of policy quality"
  - "Spelled out what is hidden from the agent and why the process is not fully Markovian"
  - "Handed out the start of lab 3 and the order of the homework"
tasks:
  - title: "Three questions to a task statement"
    text: "Any statement must answer three questions. What does the dispatcher see? What does the dispatcher decide? And by which number will we know the policy got better?"
    answer: "The dispatcher sees the cars at the four stations and the phase of the day — and nothing else. The dispatcher decides one action per step: reposition one car to another station or wait. Knowing that things got better is possible by the average income per step against a baseline policy and by one evaluation protocol for everyone: “income” in general is not yet a number, the window and the comparison point matter."
  - title: "The manual step: count one hour"
    text: "The condition is in the section “The manual step” below. Without looking at the table, count the reward per step and the next state."
    answer: "The reward is 7, the next state is (1, 2, 1, 1, morning peak). Briefly, point by point: the repositioning 3 → 4, the car is on its way, −3; the Office car returns, 1 → 2, no new sicknesses; the demand is 1 order in Residential and 2 in Family; in Residential +10, in Family there are no cars, two orders are missed, for zero reward; arrival in Family, 0 → 1, and out of Entertainment 2 → 1. Mistakes: 17 — the arriving car was counted as serving the orders of this hour; −3 — the missed orders were counted as a penalty (in the penalty city −5 per order: −3 + 10 − 5 − 5); Office 1 instead of 2 — the return of the recovered car was forgotten."
  - title: "The phase of the day and what is hidden"
    text: "Why does the state include the phase of the day, while the hour number (0–23) is redundant? And what is hidden from the agent in the scene?"
    answer: "Demand depends on the time of day: in the morning orders go to the Residential district, at night to the Entertainment district. Without the phase, two different hours with the same number of cars would become indistinguishable, and the state would stop being Markovian. There are five phases, so the hour number is redundant: the exact hour only determines the phase. What is hidden is the remaining duration of a sickness: the dispatcher sees that a car has left but does not know for how many days — so the process is not fully Markovian, and this is an honest simplification of the model."
  - title: "Exit question"
    text: "Why does a working reset() / step() interface still not mean that the MDP and the metric are chosen correctly?"
    answer: "The contract is not a formalisation: the loop does not crash, but the composition of the state, the reward and the metric were chosen by you, and the library does not check them. The metric is not the reward: it is the average income per step in a window, not the sum over a run and not the signal of a single step. And an honest comparison is only against baseline policies under one protocol of the run and the evaluation."
assignment:
  title: "Lab 3. Optimal policy for managing a fleet of vehicles"
  text: "Write the environment from scratch according to the specification, check it on the manual step, train SARSA and Q-learning, compare them with baseline policies and write the report using the template. Submission is to the teacher's personal chat by 22.12.2026, both groups."
  due: "22.12.2026"
  homework:
    title: "Full statement of lab 3"
    href: "/en/students/mai/rl/labs/03-park-taksi/"
  files:
    - title: "Technical specification: the world, the rules, the studies, the deadlines (MD, in Russian)"
      href: "/files/course/rl/lab3/lab3-spec.md"
    - title: "Report template: sections, statement checklist, run log (MD, in Russian)"
      href: "/files/course/rl/lab3/REPORT.md"
    - title: "Memo on the environment and the specification: homework order and self-check (MD, in Russian)"
      href: "/files/course/rl/lab3/pamyatka-o-srede-i-tz.md"
materials:
  - title: "Presentation of the session, group М80-203СВ-25 (08.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem10/s10-park-mashin-ot-opisaniya-k-mdp-gr-m80-203-08.12.2026.pptx"
  - title: "Presentation of the session, group М80-202СВ-25 (11.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem10/s10-park-mashin-ot-opisaniya-k-mdp-gr-m80-202-11.12.2026.pptx"
  - title: "Concepts: the terms of the course — index"
    href: "/en/students/mai/rl/terms/"
---

The session was held as a webinar: no code, no IDE and no runs. In ninety minutes an everyday description
of the dispatcher's work turned into a formal MDP card, and one hour of the fleet's work was counted by
hand. The page repeats that path; slide numbers appear along the sections.

## What the session was about

The work went in two directions. First — from the scene to the statement: what the algorithm sees, what
it chooses and by which number we will know the policy got better. Then — from the statement to the
check: the closed MDP card must explain one concrete step of the environment, and if the numbers do not
add up, the error is in the card, not in the step.

This is a step before choosing an algorithm. In [session 9](/en/students/mai/rl/seminars/09-tablica-ili-nejroset/)
we chose where knowledge lives — in a table or in a net; here — how to state a task at all, so that it
can be trained and compared honestly.

## The dispatcher's task: the car fleet

The scene is a city with four taxi stations: the **Residential district**, the **Office** district, the
**Entertainment** district, the **Family** district. The fleet has five cars, and their distribution
changes every hour — through repositionings, sickness and returns.

- **Actions.** Every hour the dispatcher makes one decision: reposition one car to another station or
  wait. There are 13 actions in total: 12 repositionings between stations and waiting.
- **Time.** The environment step is one hour, a day is 24 steps. A run starts at 07:00, the hours go on
  without a reset.
- **Demand.** It depends on the phase of the day. There are five phases — night, morning peak, day,
  evening peak, late evening; the exact hour only determines the phase, so the hour number (0–23) does
  not enter the state.
- **Sickness.** At the start of an hour every car at a station goes on sick leave with probability 0.005
  for 2–6 days and returns to the same station. A car on its way does not fall ill.
- **Income.** +10 for a served order, −3 for a repositioning. One car serves no more than one order per
  hour, extra orders are missed without a penalty.
- **A repositioning from an empty station** is not executed and costs nothing — it is waiting.
- **The start of a run.** At the beginning each of the five cars goes to one of the four stations with
  equal probability, according to the seed of the run, and then the hours go on without a reset.

Demand is given by two tables from the specification: how many orders arrive per hour and in which
districts.

| Phase | Hours | Drivers | Orders per hour | District weights 1 · 2 · 3 · 4 |
|---|---|---|---|---|
| Night | 23:00–06:59 | asleep — do not serve | 0: 0.8 · 1: 0.2 | 0.15 · 0.05 · 0.70 · 0.10 |
| Morning peak | 07:00–10:59 | working | 0: 0.1 · 1: 0.15 · 2: 0.35 · 3: 0.4 | 0.45 · 0.25 · 0.05 · 0.25 |
| Day | 11:00–16:59 | working | 0: 0.35 · 1: 0.4 · 2: 0.2 · 3: 0.05 | 0.10 · 0.30 · 0.20 · 0.40 |
| Evening peak | 17:00–21:59 | working | 0: 0.15 · 1: 0.3 · 2: 0.35 · 3: 0.2 | 0.30 · 0.20 · 0.40 · 0.10 |
| Late evening | 22:00–22:59 | working | 0: 0.7 · 1: 0.3 | 0.10 · 0.10 · 0.75 · 0.05 |

The probabilities of the orders in a row sum to one, and the district weights in a row sum to one as
well. The same picture on a diagram: [phases of the day and demand](/img/course/rl/lab3-day-phases.png).

What makes it hard is that demand is random, a repositioning takes an hour and the car does not work
during that hour, and a missed order hurts the income. So the question “reposition or wait” is not
decided by eye.

## The environment contract: as in Gymnasium

Gymnasium here is a contract of interaction, not a ready-made solution. The library defines the
interface, while the MDP and the metric are chosen by you.

- **Your own class.** The environment is your own class with the methods `reset()` and `step(a)`. There
  is no need to import `gymnasium`: repeating the style is enough.
- **`reset()`** starts the interaction and returns the initial state.
- **`step(a)`** takes an action, performs the transition and returns the next state and the reward. The
  state and the reward are mandatory; the rest is returned by the developer.
- **No terminal.** `step()` never reports an end: the episode does not end, the run has no last step.
- **Randomness.** Only through `random.Random(seed)`. The agent and the environment have separate
  generators — otherwise the evaluation and the training influence each other, and the run is not
  reproducible.

The library itself does not check the composition of the state, does not check the reward and does not
choose the metric. It does not know at all what task you have inside.

![The environment contract: reset() returns the state, step(a) — the next state and the reward; there is no terminal](/img/course/rl/s10-gym-contract.png)

*The diagrams are clickable — click a picture to zoom in.*

## The manual step: count one hour by hand

The scenario is fully defined: demand and sickness are given in the condition, there is no need to guess
the generator. The warm-up is on slides 21–23.

**The condition.** Morning peak, 09:00. At the stations: Residential — 1 car, Office — 1,
Entertainment — 2, Family — 0. One Office car is sick and returns at the start of this step. The action
is a repositioning 3 → 4, from Entertainment to Family. There are no new sicknesses. The demand of the
hour is 3 orders: one in the Residential district, two in the Family district.

The order inside a step is fixed, and every point is counted — including by reward:

| Point | What happens | Reward |
|---|---|---|
| 1. Action | The repositioning is executed: there is a car in Entertainment, 2 → 1, the car is on its way | −3 |
| 2. Sickness | Office: 1 → 2, the recovered car has returned; no new sicknesses | 0 |
| 3. Demand | By the condition: 1 order in Residential, 2 in Family | 0 |
| 4. Service | Residential: 1 car and 1 order → served; in Family there are no cars, the repositioning is still on its way → two orders missed | +10 and 0 |
| 5. Arrival | The repositioning completes: Family 0 → 1 | 0 |

**The answer:** the reward per step is **7**, the next state is
**(1, 2, 1, 1, morning peak)**. Adding down the column: $-3 + 10 + 0 + 0 = 7$.

The typical mistakes are visible by the number:

| What came out | Which point was missed |
|---|---|
| 17 | Arrival: the arriving car was counted as serving the orders of this hour |
| −3 | Service: the missed orders were counted as a penalty — in the penalty city at −5 per order, that is $-3 + 10 - 5 - 5 = -3$ |
| Office 1 instead of 2 | Sickness: the return of the recovered car was forgotten |

Was the repositioning a mistake? For this hour — worse: 7 against 10 if the agent had waited. But the car
is now in Family, where the morning demand is higher than in Entertainment. One step does not judge an
action: the metric is counted over a window, and γ links the hours.

![Diagram of the manual step: four stations before and after the hour, repositioning 3 → 4, total 7 and the state (1, 2, 1, 1, morning peak)](/img/course/rl/s10-manual-step.png)

## The MDP card: six slots and the type of task

The card was assembled in pairs of slides — slides 25–39. The card has six slots (S, A, p, R, γ, metric)
plus the type of task; in the report template these are seven questions of section 1.

| Slot | What is in it |
|---|---|
| Type of task | Continuing: there is never a terminal, the sum of rewards without discounting diverges |
| S — state | Cars at stations 1, 2, 3, 4 and the phase of the day; up to 126 distributions × 5 phases = up to 630 states |
| A — actions | 13: 12 repositionings and waiting |
| p — transition | Two sources of randomness: demand (the number of orders and the districts) and sickness |
| R — reward | +10 for a served order, −3 for a repositioning, a missed order — 0 |
| γ — discount | $\gamma = 0.95$: makes the sum finite |
| Metric | Average income per step over the last 2000 steps — about 83 days |

Let us separate two different numbers. The **reward** is the signal per step, what was received now. The
**metric** is the way to evaluate a policy: the average income per step in a fixed window of 2000 steps,
against baseline policies and under one protocol for everyone. The window, the baseline policies and the
protocol are chosen before the run, not after the results.

What is hidden from the agent. The dispatcher does not know how many days a car that has left will still
be sick, and does not know the future demand. So the process turns out **not fully Markovian** — this is
an honest simplification of the model, and the report has a place for it, “Simplifications”.

![The MDP card: six slots and the type of task; up to 630 states, 13 actions, γ = 0.95, a window of 2000 steps](/img/course/rl/s10-mdp-card.png)

*A visual summary of the MDP card — the same six slots and the type of task.*

## What to take away from the session

The MDP card is exactly the statement of the homework. Five thoughts with which the session came to its
summary:

1. **The state** is what is needed for a decision, not what is easy to measure.
2. **The action** is thirteen options, a repositioning or waiting.
3. **The transition** is the action plus two sources of randomness, demand and sickness.
4. **The task is continuing**, the discount is $\gamma = 0.95$, there is no terminal.
5. **The metric** is the average income per step in a window of 2000 against baseline policies; the
   window and the protocol are chosen before the run.

The terms of the session are in “Concepts”: [MDP](/en/students/mai/rl/terms/31-mdp/),
[Policy](/en/students/mai/rl/terms/27-strategiya-politika/),
[Discounting γ](/en/students/mai/rl/terms/25-diskontirovanie-g/),
[Episodic and continuing task](/en/students/mai/rl/terms/39-epizodicheskaya-i-nepreryvnaya-zadacha/),
[The Markov property](/en/students/mai/rl/terms/34-markovskoe-svoystvo/).

The exit question is on slide 44: why does a working `reset()` / `step()` interface still not mean that
the MDP and the metric are chosen correctly? A good answer contains three things: the contract is not a
formalisation, the metric is not the reward, an honest comparison is against baseline policies under one
protocol.

## What comes next: lab 3

At home everyone writes the environment from scratch according to the specification, checks it on the
same manual step — the result must be 7 and the state (1, 2, 1, 1, morning peak) — then trains SARSA and
Q-learning, compares them with the baseline policies “always wait” and random, and separately checks the
penalty city, where a missed order in a working phase costs −5.

The full series — at least 300 runs per point — and the report using the template are completed after
session 11. Submission to the teacher's personal chat is **due by 22.12.2026**. The statement, the files
and the deadlines are on [the lab 3 page](/en/students/mai/rl/labs/03-park-taksi/).
