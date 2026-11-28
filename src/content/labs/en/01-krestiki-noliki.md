---
number: 1
title: "Lab 1: tic-tac-toe — a table of values"
summary: "TD(0) from self-play experience in tic-tac-toe 3 × 3, canonisation over the eight symmetries, tuning α and ε. The environment and the position counter are ready; you write the canonisation, the agent, the run and the evaluation. A network instead of a table is optional, as a separate track."
seminar: 8
due: "by 08.12.2026, all groups"
---

**What the work is about.** The seventh practical session ended with minesweeper and a question: why the value table does not converge to one hundred per cent. Here is the same table, but on a game that can be enumerated in full: tic-tac-toe 3 × 3. The agent learns by playing against itself, the value of a position lives in a dictionary, the update is TD(0). Your part is canonisation, the agent, the run and the evaluation; the environment and the control counter are ready.

**What is checked.** Not whether it looks nice, but whether your code runs, whether the numbers match the control ones (5478 and 765), whether they are reproduced by your commands, and whether the report shows that you understand every step. There is no bar like "90 per cent wins" here: quality is measured against the two named opponents in both roles, and comparability comes from the methodology — 100 runs per point, median and IQR.

**A network instead of a table** is an optional track, for those who have already done the table. The statement, the criterion and the files are in the section "If you want a network".

## What you have to do

1. Read the specification (`lab1-spec.md`) and the step-by-step guide (`lab1-guide.md`): the order of work and the control points are there in full.
2. Check the environment: `python3 env.py` plays a demo game, `python3 count_positions.py` prints 5478 / 765 / 16167 / 3307. If the second number is not yours, the canonisation is broken, not the theory.
3. Write four files: the canonisation, the agent, the self-play run and the evaluation.
4. Collect the mandatory numbers: the curves for α and for ε, **the four training volumes** (100 / 1 000 / 10 000 / 100 000 episodes), the quality against the two opponents in both roles.
5. Assemble `REPORT.md`, the checklist and `run_log.jsonl`.

## The file set: what is ready and what you write

| File | What it is | Change? |
|---|---|---|
| [lab1-starter.zip](/files/course/rl/lab1/lab1-starter.zip) | the whole skeleton as one archive (with the optional network track) | — |
| [env.py](/files/course/rl/lab1/env.py) | the environment: board 3 × 3, eight lines, a draw, observation from the side to move | no |
| [count_positions.py](/files/course/rl/lab1/count_positions.py) | the control counter: 5478 / 765 / 16167 / 3307 — a check of your canonisation | no |
| [canon.py](/files/course/rl/lab1/canon.py) | canonisation: the eight symmetries, the canon of a "position and move" pair | yes |
| [agent.py](/files/course/rl/lab1/agent.py) | the value table, the ε-greedy choice, the TD update | yes |
| [train.py](/files/course/rl/lab1/train.py) | the self-play run over the α and ε points, saving the table, the log | yes |
| [eval.py](/files/course/rl/lab1/eval.py) | the evaluation: two opponents, both roles, 400 games | yes |
| [report.md](/files/course/rl/lab1/report.md) | the report template: sections, tables, room for conclusions | yes |
| [checklist.md](/files/course/rl/lab1/checklist.md) | the criteria checklist: fill the "where in the report" column | yes |
| [deliverables.md](/files/course/rl/lab1/deliverables.md) | what I want to receive: the package, the report, the numbers, the deadlines | read |
| [lab1-spec.md](/files/course/rl/lab1/lab1-spec.md) | the full technical specification v1.0 | read |
| [lab1-guide.md](/files/course/rl/lab1/lab1-guide.md) | the step-by-step guide: the written replacement of the class walkthrough | read |
| [voprosy-i-otvety.md](/files/course/rl/lab1/voprosy-i-otvety.md) | 20 questions with answers: canonisation, the sign of the target, training volumes, saving tables | read |
| [README.md](/files/course/rl/lab1/README.md) | the layout of the skeleton and the order of work | read |

## The environment: a contract that does not change

```python
env = TicTacToeEnv()
obs = env.reset()                      # 9 numbers from the side to move
obs, reward, done = env.step(action)   # action — a free cell, 0..8
env.legal_actions()                    # list of free cells
env.render()                           # the board in the console
```

- **Observation** — nine numbers over cells 0..8: `1` is our mark, `−1` is the opponent's, `0` is empty. It is always counted from the point of view of the player to move, so one table serves both sides: "my mark" is always `+1`.
- **Reward** goes to the player who made the move: `+1` for a winning move, `0` otherwise. The loser sees a terminal zero: the opponent's last move gave `+1` to the opponent.
- **A terminal step** also flips the side, but that observation is never substituted: the game is over.
- **A game** is never longer than nine moves, so γ = 1: the sum of rewards is finite and there is nothing to discount.

A demo game with random moves: `python3 env.py`. The environment is self-contained — standard library only, it imports nothing from the seminar 8 package.

## The statement of the problem

| Element | Ours |
|---|---|
| State | a position on the 3 × 3 board: where the crosses are, where the noughts are, whose turn it is |
| Action | a free cell number, 0–8 |
| Reward | +1 for a win, 0 for a draw, −1 for a loss; paid at the end of the game |
| Discount | γ = 1, because a game is finite and shorter than nine moves |
| Training | TD(0) from self-play experience: `V(s) ← V(s) + α·(target − V(s))` |
| What is stored | the value of a position V(s), keyed by the canonical record |

The formal description is mandatory and without it the work is not accepted: the first question at the defence is "show me your state, your action, your reward and why γ = 1".

## Canonisation: why 765

The 3 × 3 board is symmetric: four rotations times two reflections give eight records of the same position. Until the game ends it is one position, so the table must hold one record — otherwise the table learns the same thing again on every rotation.

The convention is the same for everyone: a position is a string of nine characters `x`, `o`, `.` over cells 0..8; the canonical form is the smallest string among the eight; the side to move is not part of the record.

| What we count | How many | Where it comes from |
|---|---|---|
| Reachable positions, terminal ones included | 5478 | a full walk from the empty board, crosses move first |
| Positions after symmetries | 765 | orbits under the eight transformations of the square |
| "Position and move" pairs over non-terminal ones | 16 167 | a position plus every free cell |
| Pairs after symmetries | 3307 | a position with the move cell marked, the minimum over the eight |

All four numbers are printed by `count_positions.py`. Your table after training must hold **about 765 records**: noticeably more means the canonisation is not applied when writing, noticeably fewer means you are losing positions.

## What goes into each file

The order of work is **canon → agent → train → eval**: each next file builds on the previous one. The contracts and hints are in the header of each file, the detailed walkthrough is in `lab1-guide.md`.

### canon.py — the eight symmetries

Three functions: `transforms(cells)` — all eight records of a position, `canonical(cells)` — the minimum of them, `canonical_pair(cells, action)` — the canon of a pair "position with the move cell marked". The last one is needed for the control number 3307: a pair collapses together with the move cell, not separately.

### agent.py — the table, ε and TD

A table of position values: `value(cells)` returns a number (a new position is `0.0`, not a guess), `choose(cells, legal)` — an ε-greedy move over the free cells, `update(cells, target)` — one TD step. The target for an intermediate move is the value of the next position **with a minus sign**: the opponent moves next, and the game has zero sum. Take the randomness for ε from your own seeded generator, otherwise the number will not be reproduced.

### train.py — self-play and the log

A loop over episodes: a game, a table update on every move, the outcome at the end. After training the table is saved to a file (so that `eval.py` can evaluate it separately), and a line for the point goes to `run_log.jsonl`: `n_runs`, `seed_from`, `seed_to`, `metric`, `command`. The number of training episodes is the same for all points.

### eval.py — the evaluation protocol

Two opponents: a random one and a greedy heuristic one (win if there is a winning move; otherwise block the opponent's winning move; otherwise the centre or a corner). Per run 400 games: 100 against each opponent in each of the two roles. No training, ε = 0. This very file must reproduce the numbers from the report.

## The mandatory studies

1. **The effect of α.** With ε fixed, compare `0.05` and `0.5` against the base `0.1`: a learning curve and an explanation.
2. **The effect of ε.** With α fixed, compare `0.01` and `0.3` against the base `0.1`: a learning curve and an explanation.
3. **The four training volumes** — a separate section below: 100, 1 000, 10 000 and 100 000 episodes, with the tables saved.
4. **The quality of the learned strategy.** The trained agent against **both** opponents **in both roles** — four cells of the table, each with a share of wins as a number.
5. **The hypothesis.** "Too large an α gives shaky estimates and unstable play; too small an ε gives early fixation on a weak strategy". Confirm or refute it with your own numbers.

Your own α and ε are optional, for a plus. A bonus for those who want more: a learnable strategy instead of the ε-greedy one (softmax over preferences, the table as a critic) — the simplest actor–critic.

## The four training volumes: 100 / 1 000 / 10 000 / 100 000

In the eighth session we went through saving what has been learned: the table is a dictionary, the dictionary goes to a file through `pickle`, loading brings it back. Here this is not a formality but a working technique: 100 000 episodes are trained once, and after that the table is **loaded** and evaluated, not retrained.

We take the same table at four volumes — 100, 1 000, 10 000 and 100 000 episodes — and at each one we answer with numbers:

| Episodes | What we look at |
|---|---|
| 100 | how many records the table even has; the share of wins against the random and the greedy opponent |
| 1 000 | how the table size and the quality grew; what is still not learned |
| 10 000 | whether the plateau is reached; how much better than at 1 000 |
| 100 000 | whether the plateau holds; whether the gain is still larger than the spread |

There are two ways to 100 000, and they must be compared: train from scratch in one run, and continue from a saved checkpoint at 10 000. The question in the assignment is: does continuing give the same result as training from scratch, and why can the numbers diverge.

The questions that need an answer with a number (they are also in the report template):

1. How does the table size grow from volume to volume, and where does it stop growing?
2. At which volume does the quality reach the plateau?
3. What gives more: the training volume or the tuning of α and ε?
4. How does "from scratch, 100 000" differ from "10 000 + continue", and why?
5. Why can the gain after 100 000 be smaller than the spread between runs?
6. How do you confirm that the saved table is trained and not empty?

Save the tables for every point: the dictionary plus the parameters of the run (α, ε, number of episodes, seed) — otherwise in a day you will not know what you are evaluating.

## Requirements for the numbers

- **At least 100 independent runs per point** of the table. A run is training from scratch with its own seed.
- The number of training episodes is the same for all points and is declared in the report.
- **400 evaluation games per run**: 100 against each of the two opponents in each of the two roles.
- In the report: **the median and the IQR** of the share of wins, the spread and the run command for every point.
- At each of the four volumes (100 / 1 000 / 10 000 / 100 000) — also the median over runs, not a single number.
- `run_log.jsonl`: one line per point with the fields `n_runs`, `seed_from`, `seed_to`, `metric`, `command`.
- A slow machine: cut the number of training episodes (with a justification), then the number of evaluation games, but **never the number of runs** — that breaks comparability with the group.

## What to submit, deadlines and retake

The package is one folder: your code (`canon.py`, `agent.py`, `train.py`, `eval.py`; the environment `env.py` as issued), `REPORT.md` from the template [report.md](/files/course/rl/lab1/report.md), the filled [checklist.md](/files/course/rl/lab1/checklist.md), `run_log.jsonl`, the folder `runs/` with the saved tables and `plots/` with the curves. What exactly is checked and against which points is in [deliverables.md](/files/course/rl/lab1/deliverables.md).

**Deadline.** **By 08.12.2026, all groups** (moved by the decision of 29.11.2026). The form of submission is a file in the chat, there is no oral defence: the report, the code and the log are read.

**Retake** — one, before the eleventh practical session: 15.12.2026 (group 1) / 18.12.2026 (group 2). Format: a corrected report, the log and three to five lines "what was fixed under which checklist item". The record sheet gets the latest version.

## A checklist before sending

- `count_positions.py` prints 5478 / 765 / 16167 / 3307, the table after training holds about 765 records.
- All mandatory points are collected: α — two values against the base, ε — two against the base.
- The quality is measured against both opponents and in both roles, 100 games each.
- At least 100 runs per point, the tables carry the median and the IQR, not the mean.
- The four volumes are collected (100 / 1 000 / 10 000 / 100 000), the tables are saved and load, and the comparison "from scratch" against "continue" is there.
- The report has no `<...>` placeholders and at least three conclusions, each with a number.
- The checklist is filled and points at existing sections; `run_log.jsonl` is in place.

## Traps everyone steps into

1. **The table is not saved.** You trained 100 000 episodes, closed the laptop — and there is nothing to evaluate. `pickle.dump` after every volume, together with the parameters of the run.
2. **Canonisation only when reading.** If you canonicalise a position when looking it up but write under the raw key, the table grows towards 5478 records and stops generalising.
3. **The sign of the target in self-play.** The value of the next position enters the target with a minus sign: the opponent plays for it. Without the minus the agent cannot tell a draw from a loss — there is no reason to block a threat any more.
4. **ε during evaluation.** In evaluation ε = 0: otherwise you measure exploration, not the learned strategy.
5. **The role in evaluation.** The table is always from the side to move, so when playing second you do not flip it — the environment has already flipped the observation.
6. **The mean instead of the median.** The share of wins over 100 runs is the median with the IQR: a single outlier shifts a mean over the whole point.
7. **Different episode counts across points.** The number of training episodes is the same for all points, otherwise the curves are not comparable.
8. **A penalty for losing.** If you added `−1` for the loser in your code, declare it in the report: the numbers change with that choice.

## If you want a network instead of a table

An optional track: the same MDP, but the value is predicted instead of stored. A separate specification is [network/lab1-spec-network.md](/files/course/rl/lab1/network/lab1-spec-network.md), the skeleton is in the `network/` folder of the archive ([description](/files/course/rl/lab1/network/README.md)): the same environment, four empty modules, its own report template.

Three differences to know in advance:

- **A different criterion:** at least **90 % wins** against a random opponent over 1 000 games, seed 1042, the side alternates, the agent plays greedily. The tabular track is not measured by this criterion.
- **A replay buffer and a target network are required** — without them this is not DQN but naive Q-learning with a network; you choose the sizes and frequencies and declare them in the report.
- **The same sign of the target as in the table:** `y = r − γ(1−done)·max Q_target(s′, ·)`. The mask of occupied cells is needed twice — when choosing a move and in the target.

The files to submit are the same in meaning: `network.py`, `agent.py`, `train.py`, `eval.py`, the report. This work does not affect the assessment of the tabular track — it is a plus, not a replacement.

## What comes next

A table (this work) → a network instead of a table (optional, seminar 8) → the critic: the actor–critic method and five minutes in the results of the ninth session → Gymnasium and production frameworks in the twelfth. The work closes exam questions 19–20 (tabular TD estimation, the effect of α and ε) and 7 (how to choose an opponent for the question and prove quality with statistics).

The walkthrough of typical mistakes is at the start of the ninth practical session. If something does not add up along the way, write in the chat: a substantive question is cheaper than three wasted evenings.
