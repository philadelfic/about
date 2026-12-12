---
number: 10
title: "The car fleet: from a task description to an MDP"
summary: "A webinar without code: the dispatcher's task for a fleet of 5 cars and 4 stations turns into an MDP card. We covered the environment contract reset() / step(), walked one step by hand — reward 7 and the next state (1, 2, 1, 1, morning peak) — and assembled the card: a continuing formulation, γ = 0.95, the metric being the average income per step over the last 2000 steps. The session opens lab 3."
date: "08.12.2026 · 11.12.2026"
covered:
  - "Formulated the dispatcher's task: what the algorithm sees, what it decides and by which number we will know the policy got better"
  - "Laid out the scene: four stations, five cars, thirteen actions, a step of one hour"
  - "Took the transition apart as an action plus two randomnesses — demand and sickness"
  - "Introduced the environment contract in the Gymnasium style: an own class with reset() and step(), without importing the library"
  - "Walked one hour by hand through the five points of the step order and got reward 7"
  - "Assembled the MDP card over six slots: S, A, p, R, γ and the metric"
  - "Justified the continuing formulation: there is no terminal, the sum of rewards without discounting diverges"
  - "Separated the reward per step from the metric of policy quality"
  - "Spelled out what is hidden from the agent and why the process is not fully Markov"
  - "Handed out the start of lab 3 and the order of the homework"
tasks:
  - title: "Three questions to a task statement"
    text: "Any statement must answer three questions. What does the dispatcher see? What does he decide? And by which number will we know the policy got better?"
    answer: "The dispatcher sees the cars at the four stations and the phase of the day — and nothing else. He decides one action per step: reposition one car to another station or wait. Knowing that things got better is possible by the average income per step against a baseline policy and by one evaluation protocol for everyone: “income” in general is not yet a number, the window and the comparison point matter."
  - title: "The manual step: count one hour"
    text: "Morning peak, 09:00. At the stations: Residential — 1, Office — 1, Entertainment — 2, Family — 0. One Office car is sick and returns at the start of this step. The action is a reposition 3 → 4. There are no new sicknesses. The demand of the hour is 3 orders: 1 in the Residential district, 2 in the Family district. What are the reward and the next state?"
    answer: "The reward is 7, the next state is (1, 2, 1, 1, morning peak). Point by point: the reposition is executed, the car is on its way, −3; the Office car returns, 1 → 2, no new sicknesses; the demand is 1 order in Residential and 2 in Family; in Residential one car and one order give +10, in Family there are no cars, the reposition is still on its way, two orders are missed at zero; at the end of the hour the car arrives in Family, 0 → 1, and leaves Entertainment, 2 → 1. In total $7 = -3 + 10$. The number 17 would come out if the arriving car were counted as serving the orders of this hour; −3 — if the missed orders were counted as a penalty; Office 1 instead of 2 — if the return of the recovered car were forgotten."
  - title: "The phase of the day and what is hidden"
    text: "Why does the state include the phase of the day, while the hour number (0–23) is redundant? And what is hidden from the agent in the scene?"
    answer: "Demand depends on the time of day: in the morning orders go to the Residential district, at night to the Entertainment district. Without the phase, two different hours with the same number of cars would become indistinguishable, and the state would stop being Markov. There are five phases, so the hour number is redundant: only the phase follows from it. What is hidden is the remaining duration of a sickness: the dispatcher sees that a car has left but does not know for how many days — so the process is not fully Markov, and this is an honest simplification of the model."
  - title: "Exit question"
    text: "Why does a working reset() / step() interface still not mean that the MDP and the metric are chosen correctly?"
    answer: "The contract is not a formalisation: the loop does not crash, but the composition of the state, the reward and the metric were chosen by you, and the library does not check them. The metric is not the reward: it is the average income per step in a window, not the sum over a run and not the signal of a single step. And an honest comparison is only against baseline policies under one protocol of the run and the evaluation."
assignment:
  title: "Lab 3. Optimal policy for managing a fleet of vehicles"
  text: "Write the environment from scratch according to the specification, check it on the manual step, train SARSA and Q-learning, compare them with baseline policies and write the report using the template."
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
  - title: "Memo on the environment and the specification: environment composition, homework order (MD, in Russian)"
    href: "/files/course/rl/lab3/pamyatka-o-srede-i-tz.md"
  - title: "Concepts: the terms of the course — index"
    href: "/en/students/mai/rl/terms/"
---

The session was held as a webinar: no code, no IDE and no runs. In ninety minutes an everyday description
of the dispatcher's work turned into a formal MDP card, and one hour of the fleet's work was counted by
hand. The page repeats that path; the slides it refers to are in the presentations from the materials
below.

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
changes every hour.

- **Actions.** Every hour the dispatcher makes one decision: reposition one car to another station or
  wait. There are 13 actions in total: 12 repositionings between stations and waiting.
- **Time.** The environment step is one hour, a day is 24 steps. A run starts at 07:00, the hours go on
  without a reset.
- **Demand.** It depends on the phase of the day: in the morning orders go to the Residential district,
  during the day to the Family district, in the evening and at night to the Entertainment district. At
  night the drivers sleep: orders may arrive, but nobody serves them.
- **Sickness.** At the start of an hour every car at a station goes on sick leave with probability 0.005
  for 2–6 days and returns to the same station. A car on its way does not fall ill.
- **Income.** +10 for a served order, −3 for a reposition. One car serves no more than one order per
  hour, extra orders are missed without a penalty.

What makes it hard is that demand is random, a reposition takes an hour and the car does not work during
that hour, and a missed order hurts the income. So the question “reposition or wait” is not decided by
eye.

## The environment contract: as in Gymnasium

Gymnasium here is a contract of interaction, not a ready-made solution. The library defines the
interface, while the MDP and the metric are chosen by you.

- **An own class.** The environment is your own class with the methods `reset()` and `step(a)`. There is
  no need to import `gymnasium`: repeating the style is enough.
- **`reset()`** starts the interaction and returns the initial state.
- **`step(a)`** takes an action, performs the transition and returns the next state and the reward. The
  state and the reward are mandatory; the rest is returned by the developer.
- **No terminal.** `step()` never reports an end: the episode does not end, the run has no last step.
- **Randomness.** Only through `random.Random(seed)`. The agent and the environment have separate
  generators — otherwise the evaluation and the training influence each other, and the run is not
  reproducible.

The library itself does not check the composition of the state, does not check the reward and does not
choose the metric. It does not know at all what task you have inside.

![The contract “Agent — Fleet environment”: the agent chooses an action a, the environment answers with a transition; reset() returns the initial state, step(a) — the next state and the reward](/img/course/rl/s10-gym-contract.png)

*The diagrams are clickable — click a picture to zoom in.*

## The manual step: count one hour by hand

The scenario is fully defined: demand and sickness are given in the condition, there is no need to guess
the generator.

**The condition.** Morning peak, 09:00. At the stations: Residential — 1 car, Office — 1,
Entertainment — 2, Family — 0. One Office car is sick and returns at the start of this step. The action
is a reposition 3 → 4, from Entertainment to Family. There are no new sicknesses. The demand of the hour
is 3 orders: one in the Residential district, two in the Family district.

The order inside a step is fixed, and every point is counted:

| Point | What happens |
|---|---|
| 1. Action | The reposition is executed: there is a car in Entertainment, 2 → 1, the car is on its way; reward −3 |
| 2. Sickness | Office: 1 → 2, the recovered car has returned; no new sicknesses |
| 3. Demand | By the condition: 1 order in Residential, 2 in Family |
| 4. Service | Residential: 1 car and 1 order → +10; in Family there are no cars, the reposition is still on its way → two orders missed, at zero |
| 5. Arrival | The reposition completes: Family 0 → 1 |

**The answer:** the reward per step is **7**, the next state is
**(1, 2, 1, 1, morning peak)**. Minus three for the reposition and plus ten for the order, that is
$7 = -3 + 10$.

The typical mistakes are visible by the number. **17** — if the arriving car is counted as serving the
orders of this same hour. **−3** — if the missed orders are counted as a penalty. **Office 1 instead of
2** — if the return of the recovered car is forgotten.

Was the reposition a mistake? For this hour — worse: 7 against 10 if the agent had waited. But the car
is now in Family, where the morning demand is higher than in Entertainment. One step does not judge an
action: the metric is counted over a window, and γ links the hours.

![The manual step: the condition of the hour, the five points of the order and the answer 7 — minus three for the reposition and plus ten for a served order](/img/course/rl/s10-manual-step.png)

## The MDP card: six slots and the type of task

The MDP card is six slots that, together with the type of task, are the statement. The manual step is
checked against it too: every point of the order finds its slot.

| Slot | What is in it |
|---|---|
| Type of task | Continuing: there is never a terminal, the sum of rewards without discounting diverges |
| S — state | Cars at stations 1, 2, 3, 4 and the phase of the day; up to 126 distributions × 5 phases = up to 630 states |
| A — actions | 13: 12 repositionings and waiting |
| p — transition | Two randomnesses: demand (the number of orders and the districts) and sickness |
| R — reward | +10 for a served order, −3 for a reposition, a missed order — 0 |
| γ — discount | $\gamma = 0{,}95$: makes the sum finite |
| Metric | Average income per step over the last 2000 steps — about 83 days |

Let us separate two different numbers. The **reward** is the signal per step, what was received now. The
**metric** is the way to evaluate a policy: the average income per step in a fixed window of 2000 steps,
against baseline policies and under one protocol for everyone. The window, the baseline policies and the
protocol are chosen before the run, not after the results.

What is hidden from the agent. The dispatcher does not know how many days a car that has left will still
be sick, and does not know the future demand. So the process turns out **not fully Markov** — this is an
honest simplification of the model, and the report has a place for it, “Simplifications”.

![The closed MDP card: six slots — type of task, S, A, p, R, γ — and the metric of average income per step](/img/course/rl/s10-mdp-card.png)

## What comes next: lab 3

At home everyone writes the environment from scratch according to the specification, checks it on the
same manual step — the result must be 7 and the state (1, 2, 1, 1, morning peak) — then trains SARSA and
Q-learning, compares them with the baseline policies “always wait” and random, and separately checks the
penalty city, where a missed order in a working phase costs −5.

The full series — at least 300 runs per point — and the report using the template are completed after
session 11. Submission to the teacher's personal chat is **due by 22.12.2026**. The statement, the files
and the deadlines are on [the lab 3 page](/en/students/mai/rl/labs/03-park-taksi/).
