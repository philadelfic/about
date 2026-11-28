---
number: 1
title: "Lab 1: tic-tac-toe — a network instead of the Q-table"
summary: "The network track: DQN in tic-tac-toe 3 × 3, built by you. Only the environment is given; the network, the agent, training, evaluation and the report are yours. Acceptance criterion: at least 90 % wins against a random opponent over 1 000 games, seed 1042."
seminar: 8
due: "01.12.2026 (group 1) · 04.12.2026 (group 2)"
---

**What the work is about.** The seventh practical session ended with a question: why the value table in minesweeper does not converge to one hundred per cent. In the eighth we replaced the table with a network on chess — there was no other way, there are about 10⁴⁷ positions. Here you make the same replacement with your own hands on a game that can be enumerated in full: tic-tac-toe 3 × 3.

**What is checked.** Not whether it looks nice, but whether your code runs, whether the claimed number of wins is reproduced by your own `eval.py`, and whether the report shows that you understand every line. There is one criterion: **at least 90 % wins against a random opponent over 1 000 games, seed 1042**.

## What you have to do

1. Understand the contract of the environment. It is ready and it **does not change**: the numbers of all students must be comparable.
2. Write four files — the network, the agent, the training loop, the evaluation. Each has gaps; the header of each file says what is missing and by which formula it is computed.
3. Collect the mandatory numbers: the learning curve, the comparison with the tabular solution and one hyperparameter study.
4. Assemble the package: report, checklist, `run_log.jsonl` — and run the self-check.

## The file set

Everything is in one folder inside the archive; separately — by the links.

| File | What it is | Change? |
|---|---|---|
| [lab1-starter.zip](/files/course/rl/lab1/lab1-starter.zip) | the whole set as one archive | — |
| [env.py](/files/course/rl/lab1/env.py) | the environment: board, eight lines, a draw, observation from the side to move | no |
| [network.py](/files/course/rl/lab1/network.py) | your network: 9 inputs, 9 outputs, training is a gap | yes |
| [agent.py](/files/course/rl/lab1/agent.py) | your agent: mask, ε-greedy choice, TD target, training step | yes |
| [train.py](/files/course/rl/lab1/train.py) | your self-play: ε schedule, warmup, target network, checkpoints | yes |
| [eval.py](/files/course/rl/lab1/eval.py) | your evaluation protocol: 1 000 games, seed 1042 | yes |
| [report.md](/files/course/rl/lab1/report.md) | report template: sections, tables, room for conclusions | yes |
| [checklist.md](/files/course/rl/lab1/checklist.md) | criteria checklist: fill the "where in the report" column | yes |
| [deliverables.md](/files/course/rl/lab1/deliverables.md) | what I want to receive: package, report, criteria, deadlines | read |
| [lab1-spec-network.md](/files/course/rl/lab1/lab1-spec-network.md) | the full technical specification: statement, criterion, studies | read |
| [lab1-spec.md](/files/course/rl/lab1/lab1-spec.md) | the specification of the tabular track v1.0 — the baseline | read |
| [check_submission.py](/files/course/rl/lab1/check_submission.py) | formal self-check of the package before sending | do not touch |
| [README.md](/files/course/rl/lab1/README.md) | how the set is laid out and in which order to read it | read |

## The environment: a contract that does not change

```python
env = TicTacToe(seed=0)
obs = env.reset()                      # 9 numbers from the side to move
obs, reward, done = env.step(action)   # action — a free cell, 0..8
env.legal_actions()                    # list of free cells
env.render()                           # the board in the console
```

- **Observation** — nine numbers over cells 0..8: `1` is our mark, `−1` is the opponent's, `0` is empty. It is always counted from the point of view of the player to move. So "my mark" is always `+1`, never "the cross".
- **Reward** goes to the player who made the move: `+1` for a winning move, `0` otherwise. The loser sees a terminal zero: the opponent's last move gave `+1` to the opponent, not to us.
- **The end of a game** — three marks on one of eight lines, or a full board. Crosses move first.
- **A game** is never longer than nine moves, so γ = 1: the sum of rewards is finite and there is nothing to discount.

A demo game with random moves: `python3 env.py`. The environment is self-contained — standard library only, it imports nothing from the seminar 8 package.

## The statement of the problem

| Element | Ours |
|---|---|
| State (observation) | 9 numbers from the side to move: `1`, `−1`, `0` |
| Action | a free cell number, 0–8 |
| Reward | +1 for a winning move, 0 for a draw and intermediate moves |
| Discount | γ = 1, because a game is finite and shorter than nine moves |
| Training | TD update of Q(s, a; θ): self-play, replay buffer, target network |
| Evaluation | 1 000 games against a random player, seed 1042, side alternates, ε = 0 |

The formal description is mandatory and without it the work is not accepted: the first question at the defence is "show me your state, your action, your reward and why γ = 1".

One network plays both sides. This is legitimate exactly because the observation is always from the side to move: the position "I am the cross, the centre is taken" and the position "I am the nought, the centre is taken" reach the network identically — as `+1` on our cell. The same logic as the thirteenth plane in chess, where one number encodes whose turn it is.

### The subtlety almost everyone trips over: the sign of the TD target

If one network plays both sides and the observation is always "from me", then in the next position the opponent takes the board, and `Q_target(s′, ·)` is **their** value, not ours. The game has zero sum: their win is our loss. Therefore the second term enters the target with a minus sign:

$$
y = r - \gamma\,(1 - done)\,\max_{a' \in A(s')} Q_{\theta^-}(s', a')
$$

Verified on the reference run. Without the minus the network sees only "a win is +1, everything else is 0", stops telling a draw from a loss — there is no reason to block a threat any more — and over 1 000 evaluation games you get **549 losses**. With the minus the same 3 000 training games give 25 losses and 88 % wins. If instead of the minus you penalise yourself for a lost move (`r = −1`), that is legitimate too — but declare the choice in the report: the numbers change with it.

## What goes into each file

The order of reading and work is **env → network → agent → train → eval**: each next file builds on the previous one. Formulas and hints are in the header of each file.

### network.py — the network

A fully connected network 9 → a hidden layer → 9 on NumPy: the forward pass and saving are ready, `train_step` is missing — the backward pass and the optimiser step. MSE on the TD target, and the target is substituted **only into the column of the move that was made**: the other columns keep the current prediction, otherwise the network pulls all nine outputs towards zero at once. How many layers and why is a defence question; the answer is in the seminar section "Layer, perceptron, depth".

### agent.py — mask, ε and the target

Four gaps: the mask of occupied cells, the ε-greedy choice on top of the mask, the TD target and the training step on a batch. The mask is needed **twice** — when choosing a move and in the TD target: without it the maximum over the next position picks an impossible move and drags the estimates the wrong way. Take the randomness for ε from your own seeded generator, otherwise the number will not be reproduced by your neighbour.

### train.py — self-play and the three pillars

A loop over games: reset the environment, move, store the transition, update, next observation. Arguments, the run folder, the log and the summary are ready. The body of the loop is missing. The three pillars of DQN — the replay buffer, the target network and the ε schedule — are mandatory; you choose their sizes and frequencies and declare them in the report. On equal Q the first legal move by index is chosen: that is part of the protocol, not a detail — reproducibility rests on it.

### eval.py — the evaluation protocol

Arguments, the answer shape and the line written to `run_log.jsonl` are ready. The body of the protocol is missing: 1 000 games, the side alternates from game to game, the opponent moves uniformly at random, the agent moves greedily (ε = 0). This very file must reproduce the number from the report; "I got it in a notebook" does not count.

## The acceptance criterion and the evaluation protocol

| What | Value |
|---|---|
| Criterion | win rate ≥ 0.90 |
| Games | 1 000 |
| Seed | 1042 |
| Side of the agent | alternates: even game — as X, odd game — as O |
| Opponent | uniformly at random from the free cells |
| Agent | greedy, ε = 0, on equal Q — the first index |

`win rate` counts wins only. `score rate` is wins plus half of the draws; it is useful for the analysis, but the criterion counts wins. Print the breakdown by side separately: as X and as O the game adds up differently, and in the report this is the most interesting place.

The honesty frame — three points taken on this same environment and this same protocol (1 000 games, seed 1042):

| Point | Wins | Draws | Losses | win rate | score rate |
|---|---|---|---|---|---|
| A random player | 432 | 137 | 431 | 0.432 | 0.500 |
| The zero network (no training) | 443 | 222 | 335 | 0.443 | 0.554 |
| The network after 10 000 games | 923 | 59 | 18 | 0.923 | 0.953 |

A random player and the zero network give roughly the same — about 44 % wins. So the 90 % bar is not "a bit better than random", it is twice the starting point. On equal Q the zero network always plays the first free cell: that is already a fixed strategy, and part of its wins is its merit, not knowledge.

## The mandatory studies

1. **The learning curve.** The share of wins against the random player along training: at least five points, each 1 000 games, seed 1042. The zero network is a legitimate first point.
2. **The comparison with the table — mandatory.** The same methodology (1 000 games, seed 1042, against a random player) for your tabular solution from specification v1.0. In the report — a comparison row: wins, draws, losses of the network against the table.
3. **One hyperparameter of your choice.** The ε schedule, the buffer size or the frequency of the target network copy: before and after, two curves on one plot, a conclusion.

Training a network is stochastic, so you need **at least three** training runs with their own seeds, and the report carries the median and the spread. The numbers come from your log and are reproduced by your `eval.py`.

## What to submit, deadlines and retake

The package is one folder: `env.py` (as issued), `network.py`, `agent.py`, `train.py`, `eval.py`, `report.md`, `checklist.md`, `run_log.jsonl`, the folders `runs/` and `plots/`. What exactly must be inside and against which points I check it is in [deliverables.md](/files/course/rl/lab1/deliverables.md); the report template is [report.md](/files/course/rl/lab1/report.md), the checklist is [checklist.md](/files/course/rl/lab1/checklist.md).

**Deadline.** Before the ninth practical session starts: group М80-203СВ-25 — 01.12.2026, group М80-202СВ-25 — 04.12.2026. The form of submission is a file in the chat, there is no oral defence: the report, the code and the log are read.

**Retake** — one, before the eleventh practical session: 15.12.2026 (group 1) / 18.12.2026 (group 2). Format: a corrected report, the log and three to five lines "what was fixed under which checklist item". The record sheet gets the latest version.

## A checklist before sending

- All eight files are in place, the names are not changed.
- `env.py` is not modified.
- `python3 eval.py --ckpt runs/seed42/final.npz --games 1000 --seed 1042` reproduces the number from the report.
- The report has no `<...>` placeholders, there are at least three conclusions, each with a number.
- The checklist is filled and points at existing sections.
- `python3 check_submission.py` prints its summary with no ❌ marks.

## Traps everyone steps into

1. **`-inf · 0 = nan`.** For a terminal transition the mask on the next observation is all blocked: multiplying `-inf` by zero poisons the batch. Multiply by `(1 − done)` before masking and fix the empty maximum separately.
2. **`max` over an empty list.** A terminal observation has no legal cells — `max` over all `-inf` gives `-inf`, not a number.
3. **The mask only when choosing.** Without the mask in the TD target the estimate of the current position is pulled towards an impossible move.
4. **The target in all nine columns.** Substituting `y` into all outputs teaches the network "everything towards zero" and it stops telling moves apart.
5. **The sign of the target.** Without the minus the network cannot tell a draw from a loss — see the section about the sign.
6. **A buffer smaller than the batch.** Updating before the buffer is filled spoils the network; warmup is not a formality.
7. **Your own `random` without a seed.** The evaluation stops being reproducible — and the number from the report cannot be confirmed.
8. **`win rate` against `score rate`.** The criterion counts wins; draws do not enter it, although they give half the points.

## How long it takes

The reference run on a CPU (NumPy, a hidden layer of 32 neurons), so that you can plan:

| What | Time |
|---|---|
| 1 000 training games | ≈ 5 s |
| 3 000 training games | ≈ 14 s |
| 10 000 training games | ≈ 47 s |
| Evaluating 1 000 games | ≈ 3 s |
| The full curve: 5 points × 3 runs | a few minutes |

So the work is code and the analysis of numbers, not waiting. If one run takes minutes for you, most likely you update on every step and your batch is larger than needed.

## What comes next

A table → a network (this work) → the critic: the actor–critic method, a bonus file and five minutes in the results of the ninth session → Gymnasium and production frameworks in the twelfth. The work closes two exam questions: 22 — approximating the value function with neural networks, and 17 — Monte Carlo versus TD.

The walkthrough of typical mistakes is at the start of the ninth practical session. If something does not add up along the way, write in the chat: a substantive question is cheaper than three wasted evenings.
