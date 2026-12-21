---
number: 11
title: "Why do SARSA and Q-learning choose differently?"
summary: "A webinar without code: the same transition gives two different targets — the action actually chosen in SARSA against the maximum in Q-learning. A manual count of three rows, on-policy and off-policy, and a plan of a fair comparison for lab 3."
date: "15.12.2026 · 18.12.2026"
covered:
  - "Recalled the MDP card and the manual step of session 10: repositioning 3 → 4 gave reward 7, the next state (1, 2, 1, 1, morning peak)"
  - "Took apart one update scheme: the old value plus α multiplied by the difference between the target and the old value"
  - "Compared the targets of the two methods: in SARSA the target holds the value of the action a′ actually chosen, in Q-learning — the maximum over the table"
  - "Explained on-policy and off-policy meaningfully: SARSA evaluates what the agent actually does; Q-learning acts with exploration but evaluates the greedy policy"
  - "Counted by hand three rows of the target table on one transition: 10.8 and 1.08; 10.8 and 1.08; 5.1 and 0.51"
  - "Derived the relation of the two targets: the SARSA target = the Q-learning target + γ · (Q(s′, a′) − max); the difference 5.7"
  - "Assembled the list of unfair comparisons and the rule “everything except the update rule coincides”"
  - "Spelled out the evaluation protocol: greedily (ε = 0) in a separate environment, 20 000 steps, into the report — the average income over the last 2000 steps"
  - "Assembled the experiment matrix: eight trained points and four baseline policies, at least 300 runs per point, median and IQR"
  - "Separated a hypothesis and a conclusion: “SARSA is more cautious” without numbers is a hypothesis; a conclusion is a number together with its conditions"
tasks:
  - title: "One transition — two targets: count three rows"
    text: "The same transition as in session 10: morning peak, 09:00; s = (1, 1, 2, 0; morning peak); action a — repositioning 3 → 4; reward r = 7; s′ = (1, 2, 1, 1; morning peak). The pair (s, a) is updated for the first time, Q(s, a) = 0; α = 0.1, γ = 0.95. In s′ three actions have been visited: repositioning 2 → 1 — 4; waiting — 2; repositioning 1 → 3 — −2; the other ten are unvisited, their values are zeros. The agent has already chosen the next action a′: outcome A — a greedy choice, repositioning 2 → 1; outcome B — a random choice, repositioning 1 → 3. Fill in three rows: what stands in the target, the target and the new Q(s, a)."
    answer: "Q-learning, either outcome: the target holds the greatest value in s′ — max(4; 2; −2; 0; …) = 4; the target 7 + 0.95 · 4 = 10.8; the new Q(s, a) = 0 + 0.1 · 10.8 = 1.08. SARSA, outcome A: the target holds Q(s′, a′) = 4; the target 7 + 0.95 · 4 = 10.8; the new Q(s, a) = 1.08. SARSA, outcome B: the target holds Q(s′, a′) = −2; the target 7 + 0.95 · (−2) = 7 − 1.9 = 5.1; the new Q(s, a) = 0.51. Additionally: if waiting came up, the target 7 + 0.95 · 2 = 8.9, the new Q(s, a) = 0.89."
  - title: "When the targets coincide and when they diverge"
    text: "Compare the three rows of the table. When did the targets of the two methods coincide? When they diverged — whose target is lower? Can the SARSA target on one transition turn out to be higher than the Q-learning target?"
    answer: "Three observations. First: the next action is greedy — the targets are equal (both 10.8). Second: the next action turned out not to be greedy, and its value is less than the maximum — then the SARSA target is lower exactly by γ · (max − Q(s′, a′)); here 0.95 · 6 = 5.7. Third: higher — never, because the value of any action is not greater than the maximum. This is a fact about formulas, not about policies: a policy is not derived from one cell of the table."
  - title: "What must coincide in the two methods"
    text: "SARSA and Q-learning are compared by the medians of income. What must coincide — and what differs?"
    answer: "Everything except the update rule must coincide: the environment (city) and the scene (ordinary or penalty); training steps per run; runs per point and seeds; α, ε and γ in both methods; initialisation with zeros and the action selection rule; the evaluation protocol and the evaluation seed rule. One thing differs: which value stands in the target. If something else changed — we are comparing not the methods but two different experiments."
  - title: "Six comparisons: find the fair one"
    text: "Situations: (1) SARSA was trained for 500 000 steps, Q-learning — for 100 000, the medians were compared as they were; (2) SARSA was counted in the ordinary city, Q-learning — in the penalty city; (3) each method was trained with one run — whoever has the higher number won; (4) for Q-learning α was swept and the best was kept, SARSA was left with the first value; (5) the conclusion “SARSA is more cautious” — without the number of runs, seeds and the log; (6) SARSA and Q-learning at ε = 0.3: one environment, one set of seeds, one evaluation. Which comparison is fair and what is violated in the others?"
    answer: "The fair one is the sixth: one environment, one set of seeds, one evaluation, and the other conditions coincide as in the rule “everything except the update rule”. In the others the following is violated: different training budgets without an explicit warning (1); different environments, metrics or evaluation windows (2); comparing a single lucky run with a single unlucky one (3); tuning hyperparameters for only one algorithm (4); a conclusion about a policy without preserving the conditions, logs and robustness checks (5). Each of the five violations explains the difference in numbers by something else, not by the method."
  - title: "How to measure the quality of the learned policy"
    text: "Training is finished. How to measure the quality of the learned policy?"
    answer: "Evaluation — greedily (ε = 0) in a separate environment with a separate generator: 20 000 steps. Training does not go on in the evaluation environment; the average income over the last 2000 steps goes into the report and the log. The seed of the evaluation environment is obtained from the seed of the run by one rule for all points. Greedily — because we measure the learned table, not random steps; separately — because the evaluation changes nothing in what it evaluates; the procedure is one for all points and baselines."
  - title: "Is one run enough"
    text: "One run gave a number. Is one run enough? What goes into the report for a point?"
    answer: "Not enough: at least 300 runs per point, each run is training from scratch with its own seed. Into the report — the median and IQR over the runs of the point, the seed range and the launch command. The starting seed is a date of birth without dots (DDMMYYYY), then consecutively; in the report and the log — seed_from and seed_to. Demand and sickness are random, therefore two runs give different numbers: one run shows the luck of the draw, the median and IQR — what is robust."
  - title: "How many trained points there are and what we change"
    text: "How many trained points are there in total? What do we change from row to row — and what remains unchanged?"
    answer: "Eight trained points: the base pair sarsa and q at ε = 0.1 in the ordinary city; pairs at ε = 0.01 and at ε = 0.3; the pair sarsa_penalty and q_penalty in the penalty city. Plus four baseline policies without training: wait and random in the ordinary scene, wait_penalty and random_penalty — in the penalty one. We change exactly one condition in a row: the algorithm — between columns; ε — between rows; the price of a random mistake — by moving to the penalty city. We keep the environment, the statement, the budget, the metric and the evaluation rules unchanged."
  - title: "The penalty city: what changes and where to count the baselines"
    text: "What changes in the rules of the penalty city and where to count the baselines for it?"
    answer: "Every missed order in a working phase (not at night) costs −5 points instead of zero. Both points — sarsa_penalty and q_penalty — are counted in this same scene, and the baselines wait_penalty and random_penalty — in it too. Policies of the ordinary scene are not compared with points of the penalty city: this is the item “different environments” from the list of unfair comparisons."
  - title: "The hypothesis about caution: by which number to test it"
    text: "The hypothesis of the assignment: “the more expensive the mistake, the fewer cars SARSA repositions compared with Q-learning”. By which number to confirm or refute it?"
    answer: "By the share of steps with an executed repositioning separately by phases of the day in the ordinary and penalty scenes. An executed repositioning means there was a car at the source station; a repositioning from an empty station is not executed and costs nothing. “A more expensive mistake” is the transition from the ordinary scene to the penalty one. The share is counted on evaluation runs, like the share of served demand; if a student counts it on training runs — he states this in the report, the rule must be one for all points. Caution is behaviour, therefore it is measured by behaviour, not by income alone."
  - title: "A hypothesis or a conclusion"
    text: "The report says: “SARSA is more cautious than Q-learning”. Is this a hypothesis or a conclusion?"
    answer: "Without your numbers — a hypothesis. A conclusion is a number together with the conditions. The form of a conclusion, with blanks: “In the [ordinary or penalty] scene at ε = […] the share of steps with an executed repositioning in [phase] for SARSA is — […], for Q-learning — […]; runs — […]; medians of income — […] and […]”. At least three conclusions, each with a number from its own runs. A conclusion is true in a concrete environment and under the listed conditions; in another task it may be otherwise."
  - title: "Exit question"
    text: "How does the SARSA TD target differ from the Q-learning target and how can this difference manifest itself when an exploratory action costs dearly?"
    answer: "Three cards. First — the target: in SARSA the target holds the value of the action actually chosen next, in Q-learning — the greatest value in the next state. Second — whose policy is evaluated: SARSA is on-policy, the one the agent acts with is evaluated, including random actions; Q-learning is off-policy, the greedy policy is evaluated while the agent acts with exploration. Third — “costs dearly”: when a random action is expensive, SARSA accounts for this price in the estimate of the previous action — the target becomes lower; Q-learning does not see the price of a random action in the target. “Can manifest itself” is testable: this is the hypothesis of lab 3, it is confirmed or refuted with a number."
assignment:
  title: "Lab 3. Optimal policy for managing a fleet of vehicles"
  text: "The assignment was given at session 10 and the students already have it: write the environment from scratch according to the specification, check it on the manual step, train SARSA and Q-learning, compare them with baseline policies and write the report using the template. Session 11 is the last class before the deadline; submission is to the teacher's personal chat by 22.12.2026, both groups."
  due: "22.12.2026"
  homework:
    title: "Full statement of lab 3"
    href: "/en/students/mai/rl/labs/03-park-taksi/"
  files:
    - title: "Technical specification: the world, the rules, the studies, the deadlines (MD, in Russian)"
      href: "/files/course/rl/lab3/lab3-spec.md"
    - title: "Report template: sections, statement checklist, run log (MD, in Russian)"
      href: "/files/course/rl/lab3/REPORT.md"
materials:
  - title: "Presentation of the session, group М80-203СВ-25 (15.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem11/s11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe-gr-m80-203-15.12.2026.pptx"
  - title: "Presentation of the session, group М80-202СВ-25 (18.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem11/s11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe-gr-m80-202-18.12.2026.pptx"
  - title: "Concepts: the terms of the course — index"
    href: "/en/students/mai/rl/terms/"
---

The session was held as a webinar: no code, no IDE and no runs. In ninety minutes we went through
where the rules of the two tabular methods diverge, counted one transition by hand and assembled a
plan of a fair experiment for lab 3. The numbers of the fleet studies were not named in the session —
the students obtain them themselves.

## What the session was about

The main question of the day: why, on one and the same transition, can SARSA and Q-learning build
different targets and subsequently choose different policies? The answer to it is not in the
environment and not in the numbers but in the update rule itself. That is where we started.

This is a continuation of [session 10](/en/students/mai/rl/seminars/10-park-mashin-ot-opisaniya-k-mdp/),
where the dispatcher's task for the fleet turned into an MDP card, and one hour of work was counted by
hand: repositioning 3 → 4 gave reward 7 and the next state (1, 2, 1, 1, morning peak). The same
transition came in handy here too — it was used to compare the two targets.

## One transition — two targets

Both methods are tabular: they store the value Q(s, a) for each pair “state — action” and learn on one
step without waiting for the end. Their update scheme is one: the old value plus α multiplied by the
difference between the target and the old value. The target is the reward for the step plus γ
multiplied by the next value. The difference is one: which next value stands in the target.

**SARSA.** The target holds the value of action a′, which the agent actually chose in the next state:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\bigl[\, r + \gamma \cdot Q(s', a') - Q(s,a) \,\bigr]
$$

To update a cell, the agent first chooses a′ — by the same ε-greedy rule it acts with. A random action
also lands in the target. The name of the method is five quantities of the update in order: s, a, r,
s′, a′.

**Q-learning.** The target holds the greatest value in the next state — regardless of which action the
agent will actually perform:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\bigl[\, r + \gamma \cdot \max_{a} Q(s', a) - Q(s,a) \,\bigr]
$$

The maximum is taken over the table, not by lot: what the next step will actually be does not affect
the target.

![One transition — two targets: the update scheme is one, only which next value stands in the target differs](/img/course/rl/s11-two-targets.png)

*The diagrams are clickable — click a picture to zoom in.*

## A manual count: three rows of the table

The warm-up is the same transition as in session 10, and three rows of the target table. The numbers
in the condition are parameters of the task for the manual count, not the result of a run.

**The condition.** Morning peak, 09:00; s = (1, 1, 2, 0; morning peak); action a — repositioning
3 → 4; reward r = 7; s′ = (1, 2, 1, 1; morning peak). The pair (s, a) is updated for the first time:
Q(s, a) = 0. α = 0.1, γ = 0.95. In s′ three actions have been visited: repositioning 2 → 1 — 4;
waiting — 2; repositioning 1 → 3 — −2; the other ten are unvisited, their values are zeros. In s′ the
agent has already chosen the next action a′. Two outcomes: (A) a greedy choice — repositioning 2 → 1;
(B) a random choice — repositioning 1 → 3.

| Row | What stands in the target instead of the next value | Target = r + γ · (…) | New Q(s, a) = 0 + α · target |
|---|---|---|---|
| Q-learning, either outcome | the greatest value in s′: max(4; 2; −2; 0; …) = 4 | 7 + 0.95 · 4 = **10.8** | **1.08** |
| SARSA, outcome A | Q(s′, a′) = Q(s′, repositioning 2 → 1) = 4 | 7 + 3.8 = **10.8** | **1.08** |
| SARSA, outcome B | Q(s′, a′) = Q(s′, repositioning 1 → 3) = −2 | 7 − 1.9 = **5.1** | **0.51** |

An additional question for those who answered quickly: “What if waiting came up?” — 7 + 0.95 · 2 = 8.9;
the new Q(s, a) = 0.89.

![Maximum or the actual action: Q-learning always takes 4, SARSA takes what was chosen — 4 or −2](/img/course/rl/s11-max-or-actual.png)

The relation of the rows is an exact identity: the SARSA target = the Q-learning target +
γ · (Q(s′, a′) − max). In outcome B: 10.8 + 0.95 · (−6) = 10.8 − 5.7 = 5.1. Hence three observations:

1. The next action is greedy — the targets are equal.
2. The next action turned out not to be greedy, and its value is less than the maximum — the SARSA
   target is lower exactly by γ · (max − Q(s′, a′)); here 0.95 · 6 = 5.7.
3. The SARSA target is never higher: the value of any action is not greater than the maximum.

The third observation is a fact about formulas, not about policies. A policy is not derived from one
cell of the table: what the difference in the target leads to is shown only by a fair experiment.

## On-policy and off-policy

Two terms that were explained at the session meaningfully, not by labels.

- **On-policy** — the policy of evaluation is the same one the agent acts with: the agent's actual
  behaviour enters the evaluation, including random exploratory actions. That is how SARSA works.
- **Off-policy** — the policies are different: the agent chooses actions by one policy, with
  exploration, and evaluates another — the greedy one, without exploration. That is how Q-learning
  works.

![On-policy and off-policy: SARSA evaluates the same behaviour it acts with; Q-learning acts with exploration but evaluates the greedy policy](/img/course/rl/s11-on-off-policy.png)

In short: SARSA evaluates what it actually does. Q-learning does one thing and evaluates another.

## Caution of SARSA — a hypothesis, not a law

In the fleet a random action may cost dearly: out of thirteen actions twelve are repositionings, and
an executed repositioning costs 3 points. The definition that was spelled out at the session: if a
random exploratory action in the environment costs dearly, accounting for the actual next action may
lead SARSA to a more cautious choice. This is a testable hypothesis for a concrete setting, not a
promise of a result in any task.

It is tested with behaviour, not with income alone: by the share of steps with an executed
repositioning separately by phases of the day in the ordinary and penalty scenes. The share is counted
on evaluation runs, like the share of served demand; if a student counts it on training runs, he
states this in the report — the rule must be one for all points.

## A fair comparison: five violations

The rule of comparison: in SARSA and Q-learning all conditions except the update rule must coincide —
otherwise comparing their medians is meaningless. The environment and the scene, training steps per
run, the number of runs and seeds, α, ε and γ, initialisation with zeros, the action selection rule
and the evaluation protocol coincide. One thing differs: which value stands in the target.

Five violations that were taken apart in the session:

1. Different training budgets without an explicit warning.
2. Different environments, metrics or evaluation windows.
3. Comparing a single lucky run with a single unlucky one.
4. Tuning hyperparameters for only one algorithm.
5. A conclusion about a policy without preserving the conditions, logs and robustness checks.

Each of them explains the difference in numbers by something else, not by the method.

## The evaluation protocol

Evaluation — greedily (ε = 0) in a separate environment with a separate generator: 20 000 steps.
Training does not go on in the evaluation environment; the average income over the last 2000 steps
goes into the report and the log. The seed of the evaluation environment is obtained from the seed of
the run by one rule for all points.

Runs per point — at least 300, each run is training from scratch with its own seed. The report for a
point contains the median and IQR, the seed range and the launch command. The starting seed is a date
of birth without dots (DDMMYYYY), then consecutively: in the report and the log `seed_from` and
`seed_to` are indicated.

## The experiment matrix: eight points and four baselines

| Condition | SARSA | Q-learning |
|---|---|---|
| Base: ε = 0.1, ordinary city | `sarsa` | `q` |
| ε = 0.01 | `sarsa_eps=0.01` | `q_eps=0.01` |
| ε = 0.3 | `sarsa_eps=0.3` | `q_eps=0.3` |
| Penalty city: only the scene rule changes | `sarsa_penalty` | `q_penalty` |

Baselines without training: `wait` and `random` — in the ordinary scene, `wait_penalty` and
`random_penalty` — in the penalty one. Eight trained points in total; the whole grid is of the order
of 1.2 · 10⁹ steps.

![The experiment matrix: eight trained points and four baselines; in each row one condition changes, the method changes between columns](/img/course/rl/s11-matrix.png)

What we change and what we fix:

| Dimension | What we change | What we fix |
|---|---|---|
| Algorithm | SARSA or Q-learning | The environment, the statement, the budget and the evaluation rules |
| Exploration | ε: 0.01 and 0.3 against the base 0.1 | The other conditions inside the comparison |
| Environment | The price of a random mistake: the penalty city | The metric and the order of runs |

In each row exactly one thing changes — otherwise it is unclear what to explain the difference by.

## How to show the difference of policies

Three ways that are expected in the report:

1. A table of the learned policy “state → action” for both methods, including the night hours — with
   the seed of the run from which the policy was taken.
2. The share of steps with an executed repositioning by phases of the day — over all runs of the
   point.
3. The difference of the medians of income of the points `sarsa` and `q`.

Next to it — a plot with the given name “SARSA against Q-learning learning curves”. The table shows
what the policy of one run looks like; the conclusion is drawn over all runs of the point.

## A hypothesis or a conclusion

The phrase “SARSA is more cautious than Q-learning” without numbers is a hypothesis. A conclusion is a
number together with the conditions. The form of a conclusion, with blanks:

> In the [ordinary or penalty] scene at ε = […] the share of steps with an executed repositioning in
> [phase] for SARSA is — […], for Q-learning — […]; runs — […]; medians of income — […] and […].

At least three conclusions, each with a number from its own runs. A conclusion is true in a concrete
environment and under the listed conditions; in another task it may be otherwise.

## What to take away from the session

1. Both targets are built by one scheme — the reward plus the discounted next value; the difference is
   one — which value stands in the target.
2. SARSA is on-policy: what the agent actually does is evaluated, including random actions.
   Q-learning is off-policy: it acts with exploration, evaluates the greedy policy.
3. “Caution of SARSA” is a hypothesis; it is tested with a number — the share of steps with an executed
   repositioning by phases of the day.
4. A fair comparison: the two methods differ only in the update rule; evaluation is greedy, 20 000
   steps, window 2000; at least 300 runs per point, median and IQR.
5. A conclusion is a number together with the conditions; without conditions it is a supposition.

The terms of the session are in “Concepts”:
[SARSA](/en/students/mai/rl/terms/64-sarsa/),
[Q-learning](/en/students/mai/rl/terms/65-q-obuchenie/),
[On-policy and off-policy](/en/students/mai/rl/terms/63-on-policy-i-off-policy/),
[Caution of SARSA](/en/students/mai/rl/terms/127-ostorozhnost-sarsa/),
[Evaluation run](/en/students/mai/rl/terms/128-ocenochnyy-progon/),
[Baseline policy (baseline)](/en/students/mai/rl/terms/129-bazovaya-strategiya/),
[Training budget](/en/students/mai/rl/terms/130-byudzhet-obucheniya/),
[Conclusion with a number](/en/students/mai/rl/terms/131-vyvod-s-chislom/),
[A fair comparison](/en/students/mai/rl/terms/92-chestnoe-sravnenie/).

The exit question is on slide 46: how does the SARSA TD target differ from the Q-learning target and
how can this difference manifest itself when an exploratory action costs dearly? A good answer contains
three things: what stands in the target of each method, whose policy is evaluated, and why “can
manifest itself” is a testable hypothesis, not a promise of a result.

## What comes next: lab 3

At home — full series and the report. Submit by **22.12.2026** to the personal chat: the code of the
environment, the agents and the runs, `REPORT.md`, at least two plots in PNG as separate files and
`run_log.jsonl`. There is no oral defence. The training guideline is 500 000 steps per run; on a slow
machine not below 100 000 steps, with a note in the report. The number of runs, the window and the
evaluation order do not change.

The statement, the files and the deadlines are on [the lab 3 page](/en/students/mai/rl/labs/03-park-taksi/).
On lab 1, remarks and advice are on the portal. The next, twelfth session — skeletons for RL and the
review of the works.
