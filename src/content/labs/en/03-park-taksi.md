---
number: 3
title: "Lab 3: the optimal policy for managing a fleet of vehicles"
summary: "A continuing statement of fleet control as an MDP: the student writes the environment from scratch, SARSA and Q-learning are compared with baseline policies, at least 300 runs per point. Submitted: a report from the template, at least two PNG plots and a run_log.jsonl log."
issued: true
due: "22.12.2026"
seminar: 10
topic: 5
---

## Statement

**What the work is about.** Learn to state control as an MDP and solve it by learning from experience,
without a model of the transitions. On one scene you implement tabular SARSA (a single policy) and
Q-learning (a split policy), and explain the difference between the learned policies through the price
of a mistake.

**The statement is the same for both groups.** The task is continuing, there are no variants. Four
stations: 1 — Residential, 2 — Office, 3 — Entertainment, 4 — Family. The fleet has 5 cars, there are
13 actions: 12 repositionings between stations and waiting. A step is 1 hour, γ = 0.95, the metric is
the mean income per step over the last 2000 steps.

**Where the income comes from.** A served order gives +10, a repositioning costs −3. In the "penalty
city" a missed order in a working phase costs −5.

![The day of the fleet: phases of the day, drivers asleep at night and the weights of order districts by phase](/img/course/rl/lab3-day-phases.png)

**How it is handed out and what we write ourselves.** The work was discussed at session 10
(08.12 / 11.12, a webinar). There is no ready code: you write the environment, the agents, the runs and
the evaluation yourselves; the teacher checks the formal requirements for the environment. The first
test of the environment is the manual step from the class; the condition and the answer are in the
section "First environment test and common mistakes".

## How much to compute and how to evaluate

**Scope of runs and evaluation.** Eight trained points: the base pair SARSA / Q-learning, the points
ε = 0.01 and ε = 0.3, the "penalty city" — each with both methods. Plus the baseline policies `wait`,
`random`, `wait_penalty`, `random_penalty`.

- At least 300 runs per point; the training target is 500,000 steps per run.
- On a slow machine the volume can be reduced, but not below 100,000 steps and with a note in the report.
- Evaluation is greedy (ε = 0) on a separate environment with a separate generator, 20,000 steps.
- The report takes the mean income over the last 2000 steps, the median and the IQR.
- The first seed is your date of birth without dots (DDMMYYYY: for example, 15.03.1995 → `15031995`),
  then +1, +2 and so on.

Each run is training from scratch with its own seed; the whole grid is about **1.2 · 10⁹ steps**, so
launch independent runs in parallel processes and start early. Base parameters: α = 0.1, ε = 0.1,
γ = 0.95.

## First environment test and common mistakes

**Order of work.**

1. The MDP card in your own words — section 1 of the report.
2. The environment with `reset()` / `step()` according to the specification.
3. The manual step: the reward must come out as 7.
4. The baseline policies `wait` and `random` on a long run.
5. The agents: SARSA and Q-learning, short checks first.
6. The baselines under the evaluation protocol, on the same evaluation seeds.
7. Full series and the report.

The full manual-step walkthrough and the MDP card are on the [session 10 page](/en/students/mai/rl/seminars/10-park-mashin-ot-opisaniya-k-mdp/); the scene rules are in the technical specification.

**The manual step condition.** Morning peak, 09:00; the stations hold (1, 1, 2, 0); a sick car from the
Office station returns at the start of the step; a repositioning 3 → 4; no new sickness; three orders:
one in the Residential district, two in the Family district. Expected: the reward is **7**, the next
state is `(1, 2, 1, 1, morning peak)`.

**Common mistakes.**

- 17 instead of 7 — the arrived car served this hour's orders.
- −3 instead of 7 — missed orders were counted as a 5-point penalty, as in the penalty city
  (−3 + 10 − 5 − 5).
- "Office 1" instead of 2 — the return of the sick car was forgotten.
- Five cars on the stations almost never occur — that is correct.
- One generator for training and evaluation — the run stops being reproducible.

## Submission and files

**Deadline and submission set.** Submit to the teacher's personal chat by 22.12.2026:

- code — pure python3, no numpy, matplotlib for plots is allowed;
- `REPORT.md` from the template with a filled checklist;
- at least two matplotlib plots as separate PNG files; the exact titles are set in section 3 of
  `REPORT.md` and must be kept in `plt.title`;
- `run_log.jsonl`.

**Acceptance and retake.** At the eleventh practical session — the environment check and the SARSA
versus Q-learning comparison; full series are launched after it. Reports are discussed at the twelfth
practical session. There is no oral defence: the work is accepted by the report, the code and the log,
and the teacher checks the formal requirements for the environment. There is one retake — within two
weeks after the discussion at the twelfth practical session and before the exam day: a corrected
report, the log and three to five lines on what was fixed under which checklist item.

**Files and materials.**

- [Technical specification (v1.4)](/about/files/course/rl/lab3/lab3-spec.md).
- [Report template](/about/files/course/rl/lab3/REPORT.md).
- [Session 10 page](/en/students/mai/rl/seminars/10-park-mashin-ot-opisaniya-k-mdp/).
