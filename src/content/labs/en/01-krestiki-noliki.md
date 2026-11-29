---
number: 1
title: "Lab 1: tic-tac-toe — a table of values"
summary: "TD(0) from self-play experience in tic-tac-toe 3 × 3, canonisation over the eight symmetries, tuning α and ε. The environment and the position counter are ready; you write the canonisation, the agent, the run and the evaluation. A network instead of a table is optional, as a separate track."
seminar: 8
due: "by 08.12.2026, all groups"
---

**What the work is about.** The seventh practical session ended with minesweeper and a question: why the value table does not converge to one hundred per cent. Here is the same table, but on a game that can be enumerated in full: tic-tac-toe 3 × 3. The agent learns by playing against itself, the value of a position lives in a dictionary, the update is TD(0). Your part is canonisation, the agent, the run and the evaluation; the environment and the control counter are ready.

**What is checked.** Not whether it looks nice, but whether your code runs, whether the numbers match the control ones (5478 and 765), whether they are reproduced by your commands, and whether the report shows that you understand every step. Quality is measured against the two named opponents in both roles, and comparability comes from the methodology: at least 100 independent runs per point, median and IQR.

**A network instead of a table** is an optional track, for those who have already done the table. The statement and the criterion are in the section "Optional tracks" and in the specification, §4.

## What you have to do

1. Read the specification (`lab1-spec.md`): the MDP statement, the environment, the studies, the requirements on numbers, the submission set and the algorithm contract (§9) are there.
2. Check the environment: `python3 env.py` plays a demo game, `python3 count_positions.py` prints 5478 / 765 / 16167 / 3307, `python3 count_positions.py --check` compares your canonisation with the reference one.
3. Write four files: the canonisation, the agent, the self-play run and the evaluation.
4. Collect the mandatory numbers: the α and ε points (10 000 episodes each), the quality of the base point against the two opponents in both roles, the four training volumes (100 / 1 000 / 10 000 / 100 000) and the comparison of the two paths to 100 000.
5. Fill in `tasks-and-report.md` (the checklist lives there), assemble `run_log.jsonl` and the `runs/` folder with the saved tables.
6. Submit one archive to the chat by 08.12.2026.

## The file set: what is ready and what you write

| File | What it is | Change? |
|---|---|---|
| [lab1-starter.zip](/about/files/course/rl/lab1/lab1-starter.zip) | the ready set in one archive: environment, counter, specification, report template, four skeletons | — |
| [env.py](/about/files/course/rl/lab1/env.py) | the environment: a 3 × 3 board, eight winning lines, a draw, an observation from the side to move | no |
| [count_positions.py](/about/files/course/rl/lab1/count_positions.py) | the control counter: 5478 / 765 / 16167 / 3307, canonisation check under `--check` | no |
| [canon.py](/about/files/course/rl/lab1/canon.py) | the canonisation skeleton: only a comment with the contract | yes |
| [agent.py](/about/files/course/rl/lab1/agent.py) | the agent skeleton: the value table, ε-greedy choice, TD update | yes |
| [train.py](/about/files/course/rl/lab1/train.py) | the skeleton of the self-play run and of saving the tables | yes |
| [eval.py](/about/files/course/rl/lab1/eval.py) | the skeleton of the evaluation by the protocol | yes |
| [lab1-spec.md](/about/files/course/rl/lab1/lab1-spec.md) | the full specification: MDP, environment, studies, numbers, submission, criteria, algorithm contract | read |
| [tasks-and-report.md](/about/files/course/rl/lab1/tasks-and-report.md) | the checklist and the report template — you fill it in and submit it | fill in |

## The environment: a contract that does not change

```python
env = TicTacToeEnv()
obs = env.reset()                      # 9 numbers from the side to move
obs, reward, done = env.step(action)   # action — a free cell 0..8
env.legal_actions()                    # the list of free cells
env.render()                           # the board in the console
```

- **The observation** — nine numbers over the cells 0..8: `1` is our mark, `−1` is the opponent's mark, `0` is empty. It is always written from the point of view of the player who has to move, so one table serves both sides: "my mark" is always `+1`, and flipping signs by hand is not needed.
- **The reward** goes to the side that made the move: `+1` for a winning move, `0` in all other cases — for a draw, for a loss and for intermediate moves. The loser sees a terminal zero: the last move of the opponent gave `+1` to the opponent. There is no `−1` penalty for losing here.
- **The terminal step** flips the side too, but this observation is not used any more: the game is over.
- **A game** is no longer than nine moves, hence γ = 1: the sum of rewards is finite and there is nothing to discount.

A demo game with random moves: `python3 env.py`. The environment is self-contained — the standard library only.

## The statement of the problem

| Element | What we have |
|---|---|
| State | a position on the 3 × 3 board: where the crosses are, where the noughts are, whose move it is; in the table — the canonical record |
| Action | the number of a free cell 0–8; the set of actions depends on the position |
| Reward | +1 for a winning move, 0 for a draw, 0 for a loss (terminal zero), 0 for intermediate moves |
| Transitions | determined by the rules of the game; in self-play the agent sees a kernel that depends on ε, so the environment is non-stationary and TD evaluates the current pair of policies |
| Discount | γ = 1, because a game is finite and shorter than nine moves |
| Learning | TD(0) from self-play experience: `V(s) ← V(s) + α·(target − V(s))`, the update after the game |
| What is stored | the value of a position V(s) — an estimate of the probability of winning for the side to move; the key is the canonical record |

The formal description is mandatory: the first question at the review is "show what your state is, what the action is, what the reward is and why γ = 1". You also have to explain the three things from §8 of the specification: the record from the side to move, the terminal zero on a loss and the minimum in the greedy choice.

## Canonisation: why 765

The 3 × 3 board is symmetric: four rotations times two reflections give eight records of the same position. Until the end of the game it is one position, so the table must keep one record — otherwise the table learns from scratch on every rotation.

The convention is the same for everyone: a position is a string of nine characters `x`, `o`, `.` over the cells 0..8; the canonical form is the smallest string among all eight records; the side to move does not take part in the record.

| What we count | How many | Where from |
|---|---|---|
| Reachable positions, final ones included | 5478 | a full walk from the empty board, crosses move first |
| Positions after symmetries | 765 | orbits under the eight transformations of the square |
| Position–action pairs over non-final positions | 16 167 | a position plus every free cell |
| Pairs after symmetries | 3307 | a position with a marked cell, the minimum over eight |

All four numbers are printed by `count_positions.py`. The table keeps **non-final** positions: 627 is the maximum number of non-final canonical records, not a mandatory size at every volume; the actual size at every volume is presented by the median and the IQR over runs. The number 765 is all positions together with the final ones; final positions do not go into the table, their value is known from the outcome.

## What to write

The order of work: **canon.py → agent.py → train.py → eval.py** — every next file relies on the previous one. The four files contain only a comment with the contract: the names of the functions are yours, the reference is in the comment.

### Canonisation

Two functions: `transforms(cells)` — all eight records of a position, `canonical(cells)` — the minimum of them. The eight permutations are open in `count_positions.py` (`transforms()`); if you take them from there, arrange it as a borrowing. There is no need to implement `canonical_pair()`: that function is needed only inside the given `count_positions.py` to count the control number 3307. The comparison of your canonisation with the reference one is `python3 count_positions.py --check`.

### The agent: a table, ε and TD

The table of position values: `value(cells)` returns a number (a new position is `0.0`, not a guess), `choose(cells, legal)` — an ε-greedy move over the free cells, `update(...)` — the TD update.

The greedy choice: with probability ε a random free cell. Otherwise the move that wins the game immediately is taken unconditionally; among the rest — the **minimum** of V of the position after your move, recorded from the point of view of the opponent (it is the opponent who moves, and the value is the opponent's). A move is tried on a copy of the board: `b = env.board[:]`, `b[a] = env.turn`, checking the eight lines `WIN_LINES` from `env.py`. If the minimum of V is reached on several moves, the rule is yours — for example, the first move in the order 0–8 or a random one among the best; what matters is that the rule is the same in learning and in evaluation and is described in the report.

The randomness for ε comes from your own generator with a seed, otherwise the numbers cannot be reproduced.

### The self-play run and saving

A loop over episodes: a game by one table, then the update — **after the game, from the end, separately over the lists of crosses' moves and noughts' moves**. An episode keeps two lists of keys; each is updated from the end:

```
V[s] ← V[s] + α · (target − V[s])
target = z, if this is the last state of the list (z = +1 for the winning side, 0 on a loss or a draw)
target = V[s′] otherwise, where s′ is the next position of your own move in the same list (γ = 1)
```

There is no extra minus in front of V(s′) in this contract: s′ is recorded from your side. A single pass over half-moves, where the update takes the next position of the opponent with a minus sign, breaks the estimates: the opponent's +1 leaks into yours.

The table is saved to disk with pickle — one per run, for example `runs/{point}/{seed}.pkl`, the continuation checkpoint — `{seed}_10k.pkl`: you have to evaluate a loaded table, not the one you have just trained. `run_log.jsonl` gets a line per point with the fields `point`, `n_runs`, `seed_from`, `seed_to`, `metric`, `command`; `command` reproduces the whole point — all the trainings, the saving of the tables, the evaluation from disk and the aggregation.

### Evaluation by the protocol

Two opponents: the random one (uniformly over the free cells) and the greedy heuristic one — win if there is a winning move; otherwise block the opponent's winning move (with several threats — the first one in the order of the cells 0–8); otherwise the centre, otherwise the first free corner in the order 0, 2, 6, 8; otherwise the first free cell 0–8.

400 games per run: 100 against each opponent in each of the two roles. The evaluation is greedy, ε = 0, no learning. The random number generator of the evaluation is separate from the training one and is initialised with its own seed: the evaluation games must not spend the training sequence, otherwise the run with seed S is not reproducible. The scheme of the evaluation seed is yours, you fix it in the report and apply it in the same way for all runs.

## Mandatory studies

1. **The effect of α** at a fixed ε: `0,05` and `0,5` against the base `0,1` — the final quality (the share of wins against the random opponent, the median and the IQR over runs) and an explanation.
2. **The effect of ε** at a fixed α: `0,01` and `0,3` against the base `0,1` — the final quality and an explanation.
3. **The quality of the learned policy** — only the base point α = 0,1, ε = 0,1, 10 000 episodes: against **both** opponents **in both roles**, four cells of the table.
4. **Four training volumes** — a separate section below: 100, 1 000, 10 000 and 100 000 episodes, with the tables saved.

**The base point is one**: α = 0,1, ε = 0,1. All the points of the α and ε studies, the base point included, are trained for exactly 10 000 episodes. The base point coincides with the 10 000 volume point and is not run a second time. Your own values of α and ε are optional, announce them in the report.

**The hypothesis.** "A too large α gives a worse and less stable final quality (a lower median, an IQR above the base point); a too small ε gives fixation on a weak policy (a final quality below the base point)". Confirm or refute it with your own numbers.

## Four training volumes: 100 / 1 000 / 10 000 / 100 000

In the eighth practical session we went through how to save what is learned: the table is a dictionary, the dictionary goes to a file with `pickle`, loading returns it back. Here it is not a formality but a working technique: the table is trained once and then it is **loaded** and evaluated.

Every volume point is an independent series of trainings from scratch (not one table taken consecutively at four volumes). Every row gives the median and the IQR of the table size over runs and the quality by the evaluation protocol:

| Episodes | What we look at |
|---|---|
| 100 | how many records appear in the table at all; the share of wins against the random and the greedy opponent |
| 1 000 | how the table size and the quality grew; what is not learned yet |
| 10 000 | whether a plateau is reached; how much better than at 1 000 |
| 100 000 | whether the plateau holds; whether the gain is larger than the spread |

All volume points are taken at the base α = 0,1, ε = 0,1, with 100 runs per point.

**Two paths to 100 000.** They have to be compared with numbers:

1. training from scratch for 100 000 episodes — this is the existing 100 000 volume point, it is not run separately;
2. continuing the 10 000 checkpoint for another 90 000 episodes. On continuation the random number generator is initialised again with the same seed, its previous state is not restored (if the state of the generator is restored too, the continuation coincides bit for bit with training from scratch — that is a determinism check, not a comparison).

Questions that need an answer with a number (they are in `tasks-and-report.md` too):

1. How does the table size grow from volume to volume and where does it stop growing?
2. At which volume does the quality reach a plateau?
3. What gives the larger gain: the training volume or the tuning of α and ε?
4. How does "from scratch 100 000" differ from "10 000 + continuation", and why?
5. Why can the gain after 100 000 be smaller than the spread between runs?
6. What confirms that the saved table is trained and not empty?

## Requirements on the numbers

- **At least 100 independent runs per point** of the table. A run is training from scratch with its own seed.
- Episodes of training: for all α and ε points, the base one included, exactly 10 000; for the volume points — the volume itself. Coinciding points are run once and give one line in the log.
- **400 evaluation games per run**: 100 against each of the two opponents in each of the two roles.
- The metric is the **share of wins** (win rate) against the random opponent; the number of draws and losses goes next to it. The median and the IQR are computed over the runs of a point, the IQR is the difference of the 75th and the 25th percentiles; the table size is aggregated in the same way.
- The random number generator of the evaluation is separate from the training one; the scheme of the evaluation seed is yours and the same for all runs.
- The rule for choosing among equal V is the same in learning and in evaluation and is described in the report.
- `run_log.jsonl`: one line per point, the fields `point` (identifies the point, for example `alpha=0.1,eps=0.1,episodes=10000`; continuation — `alpha=0.1,eps=0.1,episodes=100000,continue_from=10000`), `n_runs`, `seed_from`, `seed_to`, `metric` (the median of the share of wins against the random opponent, both roles together), `command` (reproduces the whole point: all the trainings, the saving of the tables, the evaluation from disk and the aggregation — one script or a sequence of commands).
- A slow machine: **only the number of evaluation games** may be reduced, with a justification in the report. The number of runs and the mandatory volumes, including 100 000, are not reduced; plan the computation in advance and parallelise the runs over processes.

## What to submit, deadlines and retake

The set is **one archive to the chat**: the code (canonisation, agent, run, evaluation), the **filled [tasks-and-report.md](/about/files/course/rl/lab1/tasks-and-report.md)** — the checklist and the report live there — `run_log.jsonl` and the `runs/` folder with the saved tables. Plots and curves are not needed and are not submitted.

**The deadline:** **by 08.12.2026, all groups.** There is no oral defence: the report, the code and the log are read, the formal requirements are checked by a script.

**A retake is possible until the end of 13.12.2026**: a corrected archive and a short list of corrections by the checklist items are submitted.

## Checklist before sending

- `count_positions.py` prints 5478 / 765 / 16167 / 3307, `--check` confirms the canonisation; the table size is given by the median and the IQR, 627 is stated as the maximum.
- All mandatory points are taken: α — two values against the base, ε — two against the base, each point with 10 000 episodes.
- The quality of the base point — against both opponents and in both roles, 100 games each.
- At least 100 runs per point, the tables give the median and the IQR, not the mean.
- The four volumes are taken (100 / 1 000 / 10 000 / 100 000), the tables are saved and loaded, the comparison "from scratch" against "continuation" is there.
- The report has no `<...>` placeholders, at least three conclusions, each with a number.
- The checklist in `tasks-and-report.md` is marked, `run_log.jsonl` is in place and contains all the mandatory fields.

## Pitfalls everyone steps into

1. **The table is not saved.** You trained 100 000 episodes, closed the laptop — and there is nothing to evaluate. `pickle.dump` after every run, together with the parameters of the point.
2. **Canonisation only on reading.** If a position is canonised when looked up in the table but written under the raw key, the table grows to 5478 records and stops generalising.
3. **Updating during the game.** The TD target is taken after the game, from the end, separately over the lists of X moves and O moves: if you update on every half-move "with the next position of the opponent", the estimates mix and V degenerates into almost a constant.
4. **A minus in front of V(s′) in TD.** There is none in this contract: V(s′) is your own next position of your own list. A minus turns the target into playing for the opponent.
5. **ε in the evaluation.** In the evaluation ε = 0: otherwise you measure exploration, not the learned policy.
6. **The role in the evaluation.** The table is always from the side to move, so when playing second you do not flip it — the environment has already flipped the observation.
7. **The mean instead of the median.** The share of wins over 100 runs is computed as the median with the IQR: one outlier shifts a whole point in the mean.
8. **Different episodes at the points.** For α and ε — exactly 10 000, for the volume points — the volume itself; an arbitrary number of episodes makes the points incomparable.
9. **One generator for training and evaluation.** The evaluation games spend the training sequence and the run with seed S stops being reproducible.

## Optional tracks: a softmax critic and a network instead of a table

Both tracks are optional and do not affect the mandatory table part and its evaluation; 100 runs and the mandatory α, ε and volume studies are not required for them.

- **a softmax critic**: a learnable policy instead of the ε-greedy one — softmax over preferences, the value table works as the critic. You choose the rule for updating the preferences and the settings; describe them and compare the result with the base point in a separate paragraph of the report.
- **a network instead of a table**: the same MDP, but the value is predicted by a network — input 9 numbers, output 9, an experience buffer, a target network, an ε-greedy policy. The criterion: **at least 90 % wins** against the random opponent over 1 000 games, seed 1042, the side alternates, the agent plays greedily. You submit your code of the network, the run and the evaluation, and a separate `bonus-network-report.md`: the statement, the architecture and the settings, the launch command, the specified check and the conclusions.

## What comes next

The table (this work) → a network instead of a table (optional, seminar 8) → the critic: the actor–critic method and five minutes in the summary of the ninth practical session → Gymnasium and production frameworks in the twelfth. The work covers exam questions 19–20 (tabular TD evaluation, the effect of α and ε) and 7 (how to choose an opponent for a question and to prove quality with statistics).

The analysis of typical mistakes is at the start of the ninth practical session. If something does not add up along the way, write to the chat: a question of substance is cheaper than three evenings in vain.
