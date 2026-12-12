---
number: 3
title: "Lab 3: the optimal strategy for managing a fleet of vehicles"
summary: "A continuing statement of fleet control as an MDP: the student writes the environment from scratch, SARSA and Q-learning are compared with baseline strategies, at least 300 runs per point. Submitted: a report from the template, two PNG plots and a run_log.jsonl log."
issued: true
due: "22.12.2026"
seminar: 10
topic: 5
---

**What the work is about.** Learn to state control as an MDP and solve it by learning from experience,
without a model of the transitions. On one scene you implement tabular SARSA (a single strategy) and
Q-learning (a split strategy), and explain the difference between the learned strategies through the
price of a mistake.

**The statement is the same for both groups.** The task is continuing, there are no variants. Four
stations: 1 — Residential, 2 — Office, 3 — Entertainment, 4 — Family. The fleet has 5 cars, there are
13 actions: 12 transfers between stations and waiting. A step is 1 hour, γ = 0.95, the metric is the
mean income per step over the last 2000 steps.

**Where the income comes from.** A served order gives +10, a transfer costs −3. In the "penalty city"
a missed order in a working phase costs −5.

**How it is handed out and what we write ourselves.** The work was discussed at session 10
(08.12 / 11.12, a webinar). No ready environment code is handed out and there is no acceptance script:
everyone writes the environment from scratch according to the technical specification. The first test
of the environment is the manual step from the class: the reward is 7, the next state is
`(1, 2, 1, 1, morning peak)`.

**How much to compute and how to evaluate.** Eight trained points: the base pair SARSA / Q-learning,
the points ε = 0.01 and ε = 0.3, the "penalty city" — each with both methods. Plus the baseline
strategies `wait`, `random`, `wait_penalty`, `random_penalty`.

- At least 300 runs per point; the training target is 500,000 steps per run.
- On a slow machine the volume can be reduced, but not below 100,000 steps and with a note in the report.
- Evaluation is greedy (ε = 0) on a separate environment with a separate generator, 20,000 steps.
- The report takes the mean income over the last 2000 steps, the median and the IQR.
- The first seed is your date of birth without dots (DDMMYYYY), then +1, +2 and so on.

**Deadline and submission set.** Submit to the teacher's personal chat by 22.12.2026:

- code — pure python3, no numpy, matplotlib for plots is allowed;
- `REPORT.md` from the template with a filled checklist;
- at least two matplotlib plots as separate PNG files, with the titles prescribed by the template
  kept verbatim in `plt.title`;
- `run_log.jsonl`.

**Acceptance and retake.** There is no oral defence: the work is accepted by the report, the code and
the log, and the teacher checks the formal requirements for the environment. Typical mistakes are
discussed at the eleventh and twelfth practical sessions. There is one retake, within two weeks after
that discussion and before the exam day: a corrected report, the log and three to five lines on what
was fixed under which checklist item.

**Files and materials.**

- [Technical specification](/about/files/course/rl/lab3/lab3-spec.md).
- [Report template](/about/files/course/rl/lab3/REPORT.md).
- [Memo on the environment and the specification](/about/files/course/rl/lab3/pamyatka-o-srede-i-tz.md).
- [Session 10 page](/en/students/mai/rl/seminars/10-park-mashin-ot-opisaniya-k-mdp/).
