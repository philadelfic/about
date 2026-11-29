---
number: 8
title: "A net instead of a table: DQN on chess"
summary: "A session about a replacement: value stops being stored and starts being predicted. We started with the table — how it is built inside, how the agent comes for an estimate and how it writes changes, how a trained table is saved into a file (pickle) and why for a net people save weights, not examples (torch.save, a checkpoint). Then a talk about a neural network in general: a neuron as a weighted sum with a threshold, a layer and a perceptron, why depth is needed, how the number of layers is chosen. Then we weighed the tables of three games against 54 600 parameters of a net (saper 64 923 pairs, tic-tac-toe 5 478 positions, chess of the order of 10⁴⁷) and counted the main number of the session: out of 376 431 pairs “position, move” in 50 random games only 2 667 repeated, that is 0.7 %. A table dies in chess not from memory but from the absence of repeats. We assembled the MDP of chess from env.py — state 8 × 8 × 14, actions 4 672 = 64 × 73 with a mask, reward +1 / −1 / 0 and −0.005 per move, two early-exit rules — and replaced one line: it was self.table[(s, a)], it became self.net(state_tensor). What was added are the three supports of DQN: a buffer of 100 000 steps, a target net copied every 500 steps, ε from 0.3 to 0.01. Every pair trained its own net for 100 games (about 144 seconds), played against its own net and against ours — trained on 10 000 games, 64 wins and 700 draws out of 1 000 against a random player — and received the lab: a net on tic-tac-toe, no fewer than 90 % wins over 1 000 games."
date: "24.11.2026 · 27.11.2026"
covered:
  - "Opened with the question of session seven: why the table in saper does not converge to 100 % — it is not Markov, one picture hides several mine placements"
  - "Said why chess today: there are of the order of 10⁴⁷ positions, a table of that size fits into no memory — so what is left is predicting"
  - "Handed out the pack: nine chess_rl files, the graphical board, the bridge and a README; installing python-chess, torch and pygame ran in the background of the first minutes"
  - "Closed the question of session seven about saving: pickle for the Q table, torch.save for weights — “trained it, saved it, loaded it, play”"
  - "Showed the tool map: a net of 54 600 parameters, both runs of the session went on the CPU; CUDA, MPS and Colab are about another scale"
  - "Made a bet and watched a game of a trained net: 396 plies, a draw, about 26 seconds of playback — the outcome was not commented, the answer is in the third block"
  - "Assembled the MDP of chess from env.py: state 8 × 8 × 14, actions 4 672 = 64 × 73 with the mask, reward and two early-exit rules; everyone passed selftest and the number twenty appeared on the screens"
  - "Went through the “one line”: it was self.table[(s, a)], it became self.net(state_tensor); everyone showed that line in their own agent.py"
  - "Read the TD formula term by term and named the three supports: a buffer of 100 000 steps, a target net copied every 500 steps, ε from 0.3 to 0.01 — and what each of them breaks"
  - "Compared Monte Carlo and TD: one reward at the end of a game against a signal at every step; γ = 0.99 instead of one"
  - "Weighed the tables: saper 64 923 pairs, tic-tac-toe 5 478 positions and 16 167 pairs (765 and 3 307 after symmetries), chess of the order of 10⁴⁷ — against 54 600 parameters of a net"
  - "Counted the repeats: 16 944 positions, 16 798 of them unique; pairs — 376 431 encounters, 2 667 repeats, that is 0.7 %; in the middle of a game — 36 repeats over the whole sample"
  - "Every pair trained its own net for 100 games (about 144 seconds) with its own seed and evaluated it against a random player; the baseline is the zero net: 29 wins, 53 draws, 18 losses"
  - "Walked the ladder of the honest frame: 29.0 % for the zero net, 4.4 % after a thousand games, 6.4 % after ten thousand; ε at ten thousand is still 0.27 — a tenth of the schedule"
  - "Went through the loss curve and the jump: the minimum 0.0150 at game 3 020, the maximum 15.4072 at 9 220; the break coincided with the joint of two sessions, the cause is unknown — two hypotheses"
  - "Played two duels: pairs against their own net (looking at character, not the score), the final — a volunteer against the 10 000 checkpoint up to the twentieth move or a clear advantage"
  - "Handed out the lab: only env.py is ready, the rest is written by the students; the criterion is no fewer than 90 % wins against a random player over 1 000 games, the deadline — 01.12 / 04.12"
tasks:
  - title: "Task 1. What we pay for predicting"
    text: "In class the net was assembled on chess; at home it is the same replacement on a small game: tic-tac-toe 3 × 3, the value is predicted by a net instead of stored in a table. What exactly is submitted, the acceptance criterion and the deadlines are on the lab 1 page: the tabular TD(0) is the mandatory part there, the net instead of a table is an optional bonus track."
    answer: "The first price is approximation: a net is wrong where a table would be exact. The second is that training became more capricious — hence the buffer, the target net and the ε schedule. The third is computation at every step: instead of reading a dictionary by key there is a forward pass over 4 672 outputs. And in chess the replacement has a second bottom: there was nothing to store — out of 376 431 pairs “position, move” only 2 667 repeated, 0.7 %. A table learns on the second visit of a pair, and there is almost no second visit."
  - title: "Task 2. Where the 73 ways to move come from"
    text: "The output of the net is 4 672 numbers: 64 cells “from” times 73 ways to move. Break 73 into parts and explain why one format covers all moves without special cases."
    answer: "73 = 56 sliding + 8 knight + 9 promotions. Sliding: eight directions times seven distances. Knight: eight. Promotions: three directions (forward, capture left, capture right) times three pieces. Hence 64 × 73 = 4 672 — a constant for any position. There are 20 legal moves in the starting position and thousands of outputs; everything illegal is masked out."
  - title: "Task 3. Why the mask twice"
    text: "The mask is applied both when choosing a move and in the TD target. What exactly breaks if it is left only in the choice?"
    answer: "The target will drag the estimates the wrong way. Taking the maximum over the next position without a mask, we pick an impossible move, treat it as the best one — and pull the estimate of the current move towards it; the net starts learning illegal moves as good ones. An important detail: the mask mutes the outputs, but the weights learn on the whole batch — what is muted does not disappear, it stops influencing."
  - title: "Task 4. Why γ = 0.99, while in saper it was 1"
    text: "In saper the episode was short and there was nothing to discount. In chess a game is dozens of moves, yet γ is still not one. What does it insure here?"
    answer: "Bootstrapping: the target for Q is computed by the same net, and over long chains of moves the error has time to run away. A slightly shortened horizon (γ = 0.99) damps that runaway — the same logic as the buffer and the target net: three ways to keep training from falling apart. In saper γ = 1 was honest, because the sum of rewards is finite and short."
  - title: "Task 5. Three supports and what each breaks"
    text: "Support one is a buffer of the last 100 000 steps, support two is a target net with the weights copied every 500 steps, support three is ε from 0.3 to 0.01. What happens if each of them is removed in turn?"
    answer: "Without a buffer: consecutive moves are correlated — a game follows almost one path, and the net learns that path instead of the game; random batches from the buffer break the correlation. Without a target net: the target is computed by the same net we are editing — it runs away at every step and training diverges. Without the ε schedule: either always at random — we learn nothing, or always greedily — we never learn anything new; 0.3 → 0.01 is exploration first, squeezing quality afterwards."
  - title: "Task 6. Why the zero net gives 29 %, not zero"
    text: "An untrained net against a random player: 29 wins, 53 draws, 18 losses over 100 games (seed 1042, ε = 0), 3.7 seconds. Where do wins come from without any knowledge, and why does the neighbour at the desk get exactly the same number?"
    answer: "With equal Q values the first legal move by index is chosen — and that is already a fixed strategy, and a random opponent sometimes buries itself: gives away a piece, loses the queen. Hence 29.0 % wins (55.5 % if draws count as half a point). The same number for everyone — because the evaluation seed is fixed and the zero net is deterministic: the evaluation is reproducible. And this is not “the net can play” — it is a strategy without knowledge, a baseline."
  - title: "Task 7. Win rate fell — did training get worse?"
    text: "The zero net gives 29.0 % wins, after a thousand training games — 4.4 %, after ten thousand — 6.4 %. By points with draws: 55.5 %, 37.7 %, 41.4 %. How should this be read?"
    answer: "Loss is what the net learns, win rate is volume. We broke a ready deterministic strategy “first legal” and are building our own: at ten thousand that is a tenth of the schedule of a hundred thousand, ε is still 0.27. Seventy percent of draws at the ten-thousand checkpoint means “not losing”, while quality can grow with the volume of training. Comparisons between runs must use the same protocol: one thousand evaluation games, seed 1042, ε = 0, colours alternating."
  - title: "Task 8. Why the table dies not from memory"
    text: "The repeat counter over 50 random games: 376 431 encounters of pairs “position, move”, 373 764 unique, 2 667 repeats — 0.7 %. The starting position was met 50 times, the second most visited — 6. What follows for the tabular method?"
    answer: "That it has nothing to remember. The TD update changes the estimate of a pair on a repeated visit, and a repeat is a rarity: in the middle of a game, on plies twenty to thirty-nine, the whole sample had 36 repeats. Memory would be enough — repeats are not, and as the number of games grows they grow slower than the number of encounters: new positions in chess never end. That is why in chess what is left is predicting, not storing."
  - title: "Task 9. The loss jump: what we know and what we do not"
    text: "The window minimum is 0.0150 at game 3 020, then growth to 15.4072 at 9 220 and a fall to 8.3146 by ten thousand. Game lengths fall at the same time, ε fades monotonically, win rate grows slightly. What follows, and what stays unknown?"
    answer: "It follows that loss is not a measure of playing strength: what grows may be the scale of the Q estimates rather than an error about skill, and then “loss grew” does not mean “it got worse”. What is unknown is why: the break coincided with the joint of two training sessions (the second continued the first from a save), but coincidence is not a cause. Two testable hypotheses: the influence of continuing after a save — an uninterrupted run of ten thousand and a comparison of the shape of the curve; and a drift of the Q scale — replay the saves at 3 000, 6 000, 8 000 and 10 000, logging the maximum absolute Q on the same positions. This is a candidate for the lab report."
assignment:
  title: "Assignment: lab 1 — tic-tac-toe, a table of values"
  text: "Build DQN in tic-tac-toe 3 × 3 with your own hands: only the environment env.py is ready, the rest (network, agent, train, eval, report) is written from scratch. The acceptance criterion is no fewer than 90 % wins against a random opponent over 1 000 games with a fixed seed; the report must contain a comparison line with the tabular solution of session seven. Any tool: PyTorch, NumPy, CPU, Colab."
  files:
    - title: "The lab skeleton: environment, position counter, gaps to fill, report template, checklist (ZIP)"
      href: "/files/course/rl/lab1/lab1-starter.zip"
    - title: "Technical specification of the tabular track: statement, studies, deadlines (MD)"
      href: "/files/course/rl/lab1/lab1-spec.md"
  homework:
    title: "Lab 1 page: the file set, the acceptance criterion, deadlines, traps"
    href: "/en/students/mai/rl/labs/01-krestiki-noliki/"
  due: "by 08.12.2026, all groups"
materials:
  - title: "Class code and the duel — archive chess-pack-s8.zip (chess_rl, graphics, bridge, a copy of the 10 000 checkpoint)"
    href: "/files/course/rl/sem8/chess-pack-s8.zip"
  - title: "How to play against the net — README-duel (MD, in Russian)"
    href: "/files/course/rl/sem8/README-duel.md"
  - title: "The chess_rl package described: files, flags, modes (MD, in Russian)"
    href: "/files/course/rl/sem8/README-chess-rl.md"
  - title: "Entry point: modes selftest, train, eval, vs, export (chess_rl.py)"
    href: "/files/course/rl/sem8/chess_rl.py"
  - title: "Environment: board, actions, reward, early exit (env.py)"
    href: "/files/course/rl/sem8/env.py"
  - title: "The ChessNet: 54 600 parameters, input 8 × 8 × 14, output 4 672 (network.py)"
    href: "/files/course/rl/sem8/network.py"
  - title: "Agent: mask, ε-greedy choice, TD update (agent.py)"
    href: "/files/course/rl/sem8/agent.py"
  - title: "Experience buffer: the last 100 000 steps, random batches (replay.py)"
    href: "/files/course/rl/sem8/replay.py"
  - title: "Training loop: target net, checkpoints, a log of seed and machine (train.py)"
    href: "/files/course/rl/sem8/train.py"
  - title: "Evaluation against a random player: win rate, points, time (eval.py)"
    href: "/files/course/rl/sem8/eval.py"
  - title: "Export of weights to weights.bin for the C interface (export_weights.py)"
    href: "/files/course/rl/sem8/export_weights.py"
  - title: "The duel bridge: a window with the board, the rules live on the backend (duel_gui8.py)"
    href: "/files/course/rl/sem8/duel_gui8.py"
  - title: "Repeat counter: how many positions and pairs repeat (count_repeats8.py)"
    href: "/files/course/rl/sem8/count_repeats8.py"
  - title: "Deck of the session, group М80-203СВ-25 (24.11.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem8/s8-nejroset-vmesto-tablicy-gr-m80-203-24.11.2026.pptx"
  - title: "Deck of the session, group М80-202СВ-25 (27.11.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem8/s8-nejroset-vmesto-tablicy-gr-m80-202-27.11.2026.pptx"
  - title: "Webinar on the topic of the session — recording (external link, dion.vc)"
    href: "https://dion.vc/video/ed2c7f31-7200-4272-934d-f0ba889b89cc"
---

## How to read this page

The session took place on 24 November (group М80-203СВ-25) and 27 November (group М80-202СВ-25). Ninety minutes, five blocks: a bridge from session seven and a map of tools, the MDP of chess from `env.py`, “how to train and how a net differs from a table”, training and two duels, the summary and the handout of the lab. There was a lot of new material, and some questions were left without an answer in the room — this page exists so that they can be worked through calmly.

**What should become clear after reading.** How a table of values differs from function approximation, and why in chess a table fails not because of memory but because of the absence of repeats. How to assemble the MDP of chess from `env.py`: state 8 × 8 × 14, actions 4 672 = 64 × 73 with a mask, the reward and the early exit. What exactly changes in the code when a table is replaced by a net — one line. How DQN training is organised: the experience buffer, the target net, the ε schedule, the semi-gradient step. How to read the numbers of the session: 29.0 % for the zero net, 4.4 % and 6.4 % after training, what those percentages mean and why loss and playing strength are different metrics.

**What is core here and what is extra.** The core course is the MDP, a table versus approximation, the repeatability of states and generalisation, Monte Carlo versus TD, the meaning of replacing a table with a value function. All of that is needed for the exam and for the lab. The internals of neural networks — a neuron, a perceptron, layers, where to compute (CPU, GPU, Colab), how the graphics bridge works and how to export weights to C — are marked as **extra practical material**: they help with similar tasks later, but they do not add a new mandatory volume for the exam.

### Route “Review in 5–10 minutes”

For those who were in class and want a refresher. Read in order, one or two minutes per item:

1. The backbone of the session — one phrase and one change in the code: it was `self.table[(s, a)]`, it became `self.net(state_tensor)`; training stayed the same TD update → [What we did in this session](#what-we-did-in-this-session).
2. Why a table dies in chess: repeats of “position, move” pairs are 0.7 % (2 667 out of 376 431), and a table learns on a repeated visit → [No repeats: 0.7 %](#no-repeats-07).
3. The three supports of DQN and what each breaks: a buffer of 100 000 steps, a target net copied every 500 steps, ε from 0.3 to 0.01 → [The TD formula and three supports](#the-td-formula-and-three-supports).
4. What the ladder shows: 29.0 % for the zero net (55.5 % counting draws as half a point), 4.4 % after a thousand games, 6.4 % after ten thousand — training is still worse than the zero net, and that is the price of the start → [The ladder: 29.0 % → 4.4 % → 6.4 %](#the-ladder-290-44-64).
5. Loss is not a measure of playing strength: the window minimum 0.0150 at game 3 020, the maximum 15.4072 at 9 220, the cause of the jump is unknown, two hypotheses are open → [The loss curve and the jump at 3 020](#the-loss-curve-and-the-jump-at-3-020).
6. What to take into the lab: a net on tic-tac-toe, the criterion of at least 90 % wins over 1 000 games, the deadlines are on the lab page → [The link to lab 1](#the-link-to-lab-1).

### Route “Go through the session in full”

For those who were absent, and for those who want to go through it again. Follow the page top to bottom: each block relies on the previous one.

1. [What we did in this session](#what-we-did-in-this-session) — the order of blocks and the main idea.
2. [Why we translate everything into numbers](#why-we-translate-everything-into-numbers) and [notation](#notation-used-below).
3. The table: [saving what is trained](#saving-what-is-trained-the-table-goes-into-a-file), [how it keeps information](#how-the-table-keeps-information-and-how-the-agent-uses-it), [why not everything fits](#why-not-everything-fits-into-a-table), [how many records three games have](#how-many-records-three-games-have), [no repeats](#no-repeats-07), [when a table, when a net](#when-a-table-when-a-net).
4. Extra: [what a neural network is](#extra-what-a-neural-network-is) — can be read later, it does not affect the core.
5. [The MDP of chess: four pieces from env.py](#the-mdp-of-chess-four-pieces-from-envpy) — state, actions, reward, early exit.
6. [One line instead of a table](#one-line-instead-of-a-table), [the TD formula and three supports](#the-td-formula-and-three-supports), [Monte Carlo versus TD](#monte-carlo-versus-td-γ-099).
7. [Let us train](#let-us-train-a-hundred-games-and-an-honest-frame), [the ladder](#the-ladder-290-44-64), [the loss curve](#the-loss-curve-and-the-jump-at-3-020), [two duels](#two-duels-your-own-net-and-our-10000).
8. [How to repeat the experiments at home](#how-to-repeat-the-experiments-at-home) — nine steps with commands.
9. [Students’ questions and answers](#students-questions-and-answers), [self-check tasks](#self-check-tasks).
10. [The link to lab 1](#the-link-to-lab-1).

## The map of the full walkthrough

Further on the page follows the session itself, but with the places the room lacked: students’ questions are collected in a separate section, home experiments are a step-by-step instruction, and open questions are separated from established facts. The sections about the internals of neural networks are marked as extra.

## What we did in this session

This session is about a replacement: value is no longer stored, it is predicted. Five blocks, exactly
ninety minutes: organisation and the bridge from session seven — ten, the MDP of chess from `env.py` —
fifteen, “how to train and how a net differs” — twenty, “let us train and play” — thirty-five, the
summary and the lab handout — ten.

The order was this: the question of session seven (“not Markov”), the files into the chat and the
installation in the background, a minute about saving what is trained, the tool map, a bet and a game
of a trained net; then assembling the MDP — state, actions, reward, early exit; then “one line” and
the TD formula term by term with three supports; then weighing the tables, the repeat counter and the
matrix “when a table, when a net”; then every pair trained its own net, evaluated it against a random
player and played two duels — with its own net and with ours.

The spine of the session is one phrase and one change in the code: it was `self.table[(s, a)]`, it
became `self.net(state_tensor)`. Training stayed the same TD update, the choice stayed the same
ε-greedy strategy, the game stayed the same self-play; only the source of the Q number changed. The split is simple: the net is the approximator of the
action value, the policy is the ε-greedy choice on top of it; remove ε and the net becomes the policy
itself.

Below, the material is laid out as a ladder: first the table — how it is built and how it is saved;
then why it does not fit in chess; then a neural network in itself, without our task; and only then
our MDP, training and duels. So every next step rests on the previous one.

And the honest frame we kept through the whole training block: we teach a principle, we do not build a
champion. This is not AlphaZero — the same principle plus a Monte Carlo tree search and orders of
magnitude more parameters.

## Why we translate everything into numbers

An agent does not “understand” a board — it compares numbers. So the whole session is a chain of
translations: position → tensor, move → index, value → Q, learning → error, quality → win rate.
Let us see what each translation is for and what we pay for it.

1. **A decision is a comparison, and a comparison needs order.** Any “better” means “bigger”:
   `Q(s, a₁) > Q(s, a₂)`. Until the estimate is a number, no move can be chosen: the ε-greedy rule
   works with numbers only.
2. **Value is numeric by definition.** `Q(s, a)` is the expected discounted sum of rewards under a
   policy: a number, not a property of a position “by eye”.
3. **Learning is arithmetic over an error.** The TD error `δ = y − Q` is a number, the update step is
   multiplication and addition, and for a net there is also a gradient. No number — no error, no
   gradient, no learning; the “memory” of a net is numbers too: a vector of parameters θ.
4. **Numbers make the result testable.** One protocol (1 000 games, seed 1042, ε = 0) gives a
   reproducible number; “the net plays decently” can be neither compared with the tabular solution of
   session seven nor refuted. Hence the seed and the machine in the report.
5. **One numeric format — one contract for the whole system.** If the observation, the net, the mask
   and the weights export agree on one layout of numbers, replacing one node does not break the
   others: the source of the number changes, the interface stays. That is exactly why replacing “one
   line” is possible — and why the numeric format is fixed before anything is written.

**An example in words.** While an estimate lives in words — “bad”, “so-so”, “good” — nothing can be
done with it: you cannot sum the rewards of an episode, subtract the expected from the received, or
compare two options by their difference. Put numbers in: bad = −1, so-so = 0, good = +1 — and the
arithmetic works at once: the sum over an episode, the average reward, the error “expected plus one,
got minus one”. The same with any estimate: “this position looks decent” is not an argument, while
`0.42` against `−0.10` is an argument you can compare, add and put into a formula.

And an honest caveat: a translation into numbers always loses something. Any numeric record keeps only
what we decided to record — part of the information about the state is lost by construction. And the
larger the state space, the less chance a table covers it. Hence two conclusions that run through the
whole course: any record is incomplete, and any storage is limited. Next comes the concrete part, and
we start with what we already have.

## Notation used below

`s` — a state (what the agent sees), `a` — an action, `r` — the step reward, `π` — a policy (the rule
that picks an action). `V(s)` is the value of a state, `Q(s, a)` the value of a “state, action” pair;
the difference is explained in “Concepts”. `γ` — the discount, `α` — the learning step, `ε` — the share
of random probes, `θ` — the parameters of a net, `θ⁻` — its target copy. `A(s)` — the set of legal
actions in state `s`.

## Saving what is trained: the table goes into a file

Before replacing something, it is useful to see what we already have. We have a Q table — and after a
few thousand games it is worth real time. How do we not lose it?

The usual answer for data is serialisation: turn an object into a stream of bytes and write it into a
file, then read it back. For a dictionary in Python that is two lines: `pickle.dump` puts the table
into a file, `pickle.load` returns it as it was — the same dictionary with the same keys and numbers.
Nothing has to be retrained: trained it, saved it, loaded it, play.

For a net the principle is the same, but the memory is different. The memory of a table is records: a
key and a number. The memory of a net is weights: those very numbers in matrices that training
adjusts. So “save a trained net” means save the weights — and in our `train.py` that is done by
`torch.save`: a file `checkpoint_NNNNN.pt` with the weights of the net and of its target copy, the
state of the Adam optimiser, step counters and the seed. There is no experience buffer inside: it is
a consumable of training, not needed for playing. What weights are — in the section
“What a neural network is”; what a target net is — in “The TD formula and three supports”. The
optimiser (Adam here) is the rule that moves the weights along the gradient; its state is kept in the
checkpoint too. The ten-thousand-game checkpoint weighs 886 217 bytes — less than a megabyte.

The difference is only in the carrier, not in the principle: a table is data, weights are data too.
Hence the two commands you will meet in the lab: `pickle` for the tabular solution, `torch.save` for
the network one. Both answer the same question: where what has been learnt lives and how to get it
without starting from zero.

## How the table keeps information and how the agent uses it

> **Briefly, so that the rest reads easily.** A value table is a dictionary: a key, a value — and nothing
> beyond that.
>
> * **What is inside.** The key is a pair “state, action”, the value is one number: the expected sum
>   of rewards if this action is taken from this state. No rules of the game, no pictures, no
>   history — only numbers.
> * **How the agent comes for information.** It presents the key of the current position and looks
>   at the estimates of the actions: it takes the one with the bigger number (with a share of random
>   probes ε — so as not to get stuck).
> * **How the agent writes changes.** One record per step: the old number is corrected by a share α
>   of the error “expected minus received”. The first visit creates a record, a repeated one corrects
>   it.
> * **What it cannot do.** Answer about what it has not seen: a new key is a zero, not a guess.

![The Q table is a dictionary: a key “state and action” and one number; a new key is absent and the table answers with zero](/img/course/rl/s8-q-table.png)

*Figure (labels in Russian): on the left — the state the agent sees in saper; on the right — the same
position as a table key. A new key is absent, and the table answers with zero, not with a guess.*

Now the same thing in a little more detail.

The table starts empty, with zeros: “I know nothing about anything”. The agent walks, and every step
adds one line — the pair “state, action” it has just tried. In saper that is the pair “picture of
closed cells and numbers — cell number”, and the one number in it is the chance to win if this cell is
opened.

An update corrects one record, it does not recompute the whole dictionary. A reward arrives — the
bracket “expected minus received” shows how wrong the estimate was; the coefficient α decides how far
to move it. A micro-example: the estimate was 0, we opened the cell and reached a win (+1), α = 0.1:

```
0 + 0.1 · (1 − 0) = 0.1
```

If we had hit a mine with α = 0.9: `0 + 0.9 · (−1 − 0) = −0.9`. This is a repeat of session seven — if
you remember it, skim it. A small α moves the estimate by a
step, a large one almost rewrites it with the last episode.

![The Q table as a table of numbers: rows are states, columns are actions; in each row the best move is the maximum](/img/course/rl/s8-q-table-grid.png)

*Figure (labels in Russian): the same table seen as numbers — rows are states, columns are actions, and
in each row the maximum wins; on the right one TD step changes exactly one cell and leaves the rest
untouched.*

And here is the main property everything else grows from: the table knows only what it has already
met. A record appears on the first visit of a pair and is refined on repeated ones. So all its power
is in repeats. While there are many, the table fills up and converges; as soon as there are none,
there is nothing to learn from.

## Why not everything fits into a table

Before this session we had trained for four sessions on environments where a table fits. Next — three
games and one net, to see the border.

### How many records three games have

On the board there is a frame: game, records in the table, do positions repeat, a net.

| Game | Records | Do positions repeat | What comes out |
|------|---------|---------------------|----------------|
| Saper 4 × 4 | 64 923 pairs after 100 000 games | yes | the table fills up and works |
| Tic-tac-toe | 5 478 positions, 765 after symmetries; 16 167 pairs, 3 307 after symmetries | yes | a spreadsheet |
| Chess | of the order of $10^{47}$ positions | no: 0.7 % of pairs | nothing to remember |
| Our net | 54 600 parameters | does not matter | a constant for any board |

Saper: after a hundred thousand training games the table holds 64 923 pairs “position, cell” —
megabytes, but still megabytes. Tic-tac-toe: 5 478 reachable positions, 765 after symmetries — a
spreadsheet; pairs “position, move” over non-final positions — 16 167, 3 307 after symmetries. In chess there are of the order
of $10^{47}$ positions — this is the Shannon estimate, and these are positions, not games: there are
even more “position, move” pairs.

The control numbers of tic-tac-toe — 16 167 pairs and 3 307 after symmetries — are easy to recompute
with your own script; a nice line for the report. What “a pair after symmetries” means: a record of the
position with the move cell marked, minimised over the eight symmetries of the square; 765 positions
after symmetries, 627 of them non-final, and 3 307 pairs. Without this convention the number is not
reproducible, so state your convention in the report.

![The table against the net on a log scale and repeats of “position, move” pairs by game depth](/img/course/rl/s8-table-limit.png)

*Figure (labels in Russian): on the left — how many records a table needs in three games against
54 600 parameters of a net (log scale); on the right — where pairs actually repeat in 50 random games.*

### No repeats: 0.7 %

A table learns like this: a pair came — we wrote it down; came again — we corrected it. So everything
rests on repeats. We counted them.

Fifty random games, a fixed seed, python-chess rules — without our early exits (that is why 16 of the 50
games stopped at the safety limit of 400 plies: `quiet_50` and “advantage” are not counted there). This
matters: the 0.7 % is measured on a different environment than the MDP of block two, and on the
environment of the session the share of repeats would be different. Positions: 16 944 encounters,
16 798 unique — 146 extra repeats.
Pairs “position, move”: 376 431 encounters, 373 764 unique, 2 667 repeats — that is 0.7 %. By depth:
1 668 repeats on plies one to nineteen, 36 — on plies twenty to thirty-nine, 963 — after the fortieth.
That is, in the middle of a game, where the game itself is born, there are thirty-six repeats over the
whole sample. The starting position was met fifty times, once per game; the second most visited — six.

Here is the verdict: a table dies in chess not from memory but from the absence of repeats. There is
nothing to remember — every position is new. That is why it is not “inconvenient” but “impossible”.

### When a table, when a net

The matrix of three rows assembles itself. A table is the memory of what has been seen: it accumulates
only what it has already met. Tic-tac-toe — 765 positions, you see them again and again, the table
fills up and converges. Saper — 64 923 pairs, repeats exist, the table works. Chess — you will not see
almost never a position twice, there is nothing to remember, what is left is predicting.

Hence the point the whole session was built around: sometimes, apart from a neural net, there is no way
to learn at all. Not “more convenient” — a table lacks repeated visits, so approximation is needed, and a neural net is one of the possible ways. A net is not smarter than a table; it
covers what a table cannot even store. We pay with accuracy and get coverage.

And one more warning: the saper Q table cannot be reused here — the files and the environment differ.

## Extra: what a neural network is

> **Extra material.** This block helps to read the code and to understand what happens inside a net, but it does not add a new mandatory volume for the exam: the exam asks about function approximation, not about the internals of layers.

Now — about the net itself, without chess and without our task: what it is made of, why its “memory”
is numbers and why it is saved into a file.

### A neuron: weighted sum and threshold

A neuron is an affine transform plus a non-linearity: `h = relu(Wx + b)`, where `x` is the vector of
inputs, `W` the matrix of weights (each input has its own weight) and `b` the bias. In other words, a
neuron weighs its inputs, sums them, adds the bias and passes the sum through a non-linearity:

$$
a = \mathrm{relu}\Big(\sum_i w_i x_i + b\Big)
$$

The non-linearity `relu` is “replace the negative with zero”: if the total signal is negative, the
neuron stays silent; if positive, it answers with it. Without a non-linearity the composition of layers
would collapse into a single linear transform: relu is not decoration, it is the reason depth adds
anything.

The meaning is exactly what it sounds like: a weighted vote. One input pulls the answer up, another
down, the weight decides whose voice is louder. And the weights and the bias are what training
adjusts; before training they are random, and the neuron “votes” at random.

### Layer, perceptron, depth

Neurons are assembled into layers. A layer is many neurons looking at the same inputs, but each with
its own weights: one catches one pattern, another another one.

A single layer is a perceptron, the very first and most famous model. It can only draw a straight
border: “if the sum is above the threshold — yes, otherwise no”. That is not enough: the classic
example is “exclusive or”, where the answer is “yes” only when exactly one of the two inputs equals
one; a single line does not separate it, and the perceptron stops there. Formally the perceptron is a
linear classifier with the border `w·x + b = 0`, and “exclusive or” is a linearly inseparable function.

![A neuron as a weighted sum with a threshold; XOR is not separated by one line and needs a second layer](/img/course/rl/s8-neuron-xor.png)

*Figure (labels in Russian): on the left — one neuron with weights and a threshold; on the right — the
four XOR points: however you move a line, classes 0 and 1 end up on one side.*

Two or more layers fix that trouble: the first layer builds simple features from the inputs, the second
— combinations of those features, the third — combinations of combinations. That is the meaning of
depth: not “remember all combinations” but layer features on top of each other. For a board it looks
like this: the first layer sees “there is a piece on this cell”, the second — “the knight stands on the
edge”, the third — “the knight is on the edge and under attack”.

![A net in layers: input 8 × 8 × 14, two convolutions, fully connected layers, output 4 672; the lines between neurons are weights](/img/course/rl/s8-net-layers.png)

*Figure (labels in Russian): the input, two convolutional layers, fully connected layers and the output;
the lines between neurons are weights, and training adjusts their values. What exactly sits in the 14
input channels and in the 4 672 outputs — in the section “The MDP of chess” below. Hence “save what is trained”
means “save the file of weights”.*

### How many layers are needed

The rule is simple: as many as are needed to express the dependency — and no more. Every extra layer
costs computation and data, and the gain is not guaranteed: a too deep net on a small task will simply
remember the examples and unlearn to generalise.

The universal approximation theorem guarantees that one hidden layer is enough to approximate a
continuous function on a compact set — but says nothing about the required width or about
trainability. So depth and width are chosen on a held-out set, not from a theorem: one starts small,
looks at the loss and at the quality, adds one at a time and watches whether the gain pays off. A too
deep net on a small task overfits. The width of a layer is the same story.

Our net is consciously small: two convolutions and two fully connected layers, 54 600 parameters;
exactly this number is printed by `--selftest`. Where it comes from — in the section “Actions”, where
14 input channels and 4 672 outputs are already defined. A convolution is a layer that looks at a small window of the board
(three by three) and does it identically across the board: that way the knowledge “what a piece on a
cell means” is carried from cell to cell, and fewer parameters are needed. Both runs of the session
went on the CPU — this net is enough.

### Where to compute: CPU, GPU, Colab

The size of the net is a deliberate choice of the course, so the tool map is short.

* **Windows without a graphics card** — an ordinary laptop and `pip install torch chess numpy pygame`.
* **Windows with NVIDIA** — CUDA exists and installs in gigabytes; we have not measured any gain for
  our net and do not promise one: a card pays off on big nets and big data.
* **Mac on Apple Silicon** — torch supports MPS, but our net is fine on the CPU.
* **Google Colab** — no installation, a free GPU; the nightly 100 000 games go there. There is no duel
  window there: we play in text (`--vs`).

The framework map is separate from the hardware map: we use PyTorch; TensorFlow, Keras and JAX share
the principles and differ in syntax. For our net it is a matter of taste, for big tasks — of scale.

### Weights are the memory

We have already said: the memory of a net is not examples but weights. Now it is clear why. A net is a
function: a board goes in, numbers come out; all its “knowledge” is the concrete values of the weights
in the matrices. To train a net means to pick those numbers: make a forward pass, compute the error,
move the weights towards a smaller error, repeat.

Two consequences follow, both useful further on. First: saving what is trained means saving the weights
(we have seen it already: a checkpoint, less than a megabyte). Second: a net answers unseen keys — not
“I have no such record” but “judging by similar ones, the estimate is like this”. That is called
generalisation, and that is exactly what we pay with accuracy for.

## The MDP of chess: four pieces from env.py

Now our task. An environment is an MDP, the tuple ⟨S, A, P, R, γ⟩: states, actions, transitions,
rewards and discount. Chess is deterministic — the rules play the role of P, and randomness comes into
the data from ε-exploration and from different games. We assembled the MDP of chess right in the code:
state, actions, reward, end of episode. Every piece was found in a file, not in a textbook. The visible
result of the block is that everyone passed `selftest` and the number twenty appeared on the screens.

### State: a board becomes an 8 × 8 × 14 tensor

Twelve channels — one per type and colour of a piece: pawns, knights, bishops, rooks, queens, kings of
white, then the same for black. The thirteenth channel is the side to move, the fourteenth is the
castling rights.

| Channel | What | Values |
|---------|------|--------|
| 0–5 | white pieces: pawn, knight, bishop, rook, queen, king | 1.0 where the piece stands, otherwise 0 |
| 6–11 | the same six types, black | the same |
| 12 | side to move | 1.0 — white to move, 0.0 — black, fills the whole plane |
| 13 | castling rights | one number per board — the sum of four weights: white K 1.0, white Q 0.5, black k 0.25, black q 0.125 |

A note on dimensions: in mathematics one writes H × W × C (height, width, channels), in torch the
tensor is `(N, C, H, W)` — here `(N, 14, 8, 8)`. That is 896 numbers per position. And do not confuse:
the state is not the board, it is exactly this tensor; part of the information of the position is
deliberately absent from it.

And immediately the second question, more important than the first: what is missing from these fourteen channels that the position does
have? En passant — missing. The history of moves — missing too: the net does not know how we got here.
An honest caveat, familiar from session seven: like the picture in saper, the tensor does not define
everything.

Why not a FEN string? FEN is possible, but then the net learns to parse text. A tensor is the geometry
of the board at once, and a convolution sees the neighbourhood of cells that a string does not have;
AlphaZero does the same.

### Actions: 4 672 = 64 × 73 and the mask

The output of the net is 4 672 numbers: sixty-four cells “from” times 73 ways to move. The
seventy-three fall into three parts: 56 sliding moves (eight directions times seven distances), 8
knight moves, 9 promotions (three directions times three pieces — knight, bishop, rook; a promotion to a queen goes through a sliding plane. One format covers all moves without
special cases — the same encoding as in AlphaZero.

![Input 8 × 8 × 14, the ChessNet architecture and the output of 4 672 with the mask of illegal moves](/img/course/rl/s8-chessnet.png)

*Figure (labels in Russian): on the left — the fourteen input planes; in the middle — the layers and the
number of parameters in each; on the right — the 64 × 73 output: green cells are the twenty legal moves
of the starting position, dark ones are minus infinity from the mask.*

Parameters by layer: a 3 × 3 convolution from 14 channels to 16 — 2 032; the second one, 16 to 16 —
2 320; after the convolutions the 16 × 8 × 8 map is flattened into 1 024 numbers; fully connected
1 024 → 8 — 8 200; output 8 → 4 672 — 42 048. The total, 54 600, is the “memory” of the net.

There are twenty legal moves in the starting position and thousands of outputs. Everything illegal is
muted with minus infinity so that the choice never falls on a forbidden move. And it is muted twice —
when choosing a move and in the TD target: without the mask in the target, the maximum over the next
position takes an impossible move and the target drags the estimates the wrong way. In the code this is
literally minus infinity (`q[mask == 0] = -np.inf`), not “a very small number”: then neither the choice
nor the maximum in the target can take a forbidden move.

Two important details. First: the mask mutes the outputs, but the weights learn on the whole batch —
what is muted does not disappear, it stops influencing. Second: the net answers instantly, because one
forward pass gives all 4 672 Q values at once, and the choice is an argmax over the masked vector, not
an enumeration of moves.

### Reward and two early exits

The reward is simple: plus one for a win, minus one for a loss, zero for a draw and minus 0.005 for
each own move. The penalty per move is not a punishment but a hint: a shorter game means a faster
signal. Why 0.005 and not 0.01? It is a hyperparameter: a stronger penalty makes the net hurry and
wander; in the lab it can be turned.

The end of an episode has two early-exit rules. First: material advantage above five pieces — a win for
the side with the advantage; “advantage” here is the difference in the number of pieces, kings are not
counted, pawns are counted. Second: fifty plies without a capture — a draw. We do not play to mate: in
class that is hours, not minutes.

## One line instead of a table

We have already understood the main thing about the table and the main thing about the net. What is
left is to connect them: how the table is replaced.

How do we train? In saper the agent learned with a table: a pair “state, cell” and one number. In chess
there are more than $10^{47}$ such pairs — the table does not fit. The way out has been known for long:
do not store the value, compute it — that is what function approximation means.

In the code this is one line. It was `self.table[(s, a)]`, it became `self.net(state_tensor)`. Everything
else is the same TD update, the same ε-greedy strategy, the same self-play. A net is simply another
way to get the same Q number: a dictionary that can answer unseen keys.

### The TD formula and three supports

The training target is the same for a table and for a net; read it term by term: the reward plus
gamma times the best Q of the next position over legal moves. For a net the target is computed by the
target net — a copy of the weights θ⁻ that is not trained but rewritten:

$$
y = r + \gamma \cdot \max_{a' \in \text{legal}} Q_{\theta^-}(s', a')
$$

With approximation it is not a cell that is updated but the parameters: the target is taken as a
constant and a semi-gradient step is made on the squared error (semi-gradient: the target y is treated as a
constant and is not differentiated through) —

$$
L(\theta) = \big(y - Q_\theta(s,a)\big)^2, \qquad \theta \leftarrow \theta - \alpha \nabla_\theta L
$$

The target `y` is treated as a constant here — it is not differentiated through. That is why the step
is called semi-gradient: the gradient is taken over the current estimate only.

while in the tabular case the same step is a write into one cell:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\,\big(y - Q(s,a)\big)
$$

The buffer, the target net and the ε schedule improve the stability of DQN, but they are not a universal guarantee of convergence. The first is the experience buffer of the last
hundred thousand steps: without it consecutive moves are correlated and the net learns one path, not
the game. The second is the target net, a frozen copy of the weights rewritten every five hundred
steps: without it the target is computed by the same net we are editing and runs away at every step.
The third is the epsilon schedule from 0.3 to 0.01: without it training is either always at random or
always greedy. The schedule is linear: ε = 0.3 − 0.29·(N / 100 000), where N is the game number; hence
0.2971 at a thousand and 0.2710 at ten thousand — ten percent of the schedule.

The other hyperparameters of the session: batch of 64 transitions, Adam with step 10⁻⁴, the first
1 000 steps the agent only fills the buffer (warmup) and does not learn, the loss is the squared error
between Q(s, a; θ) and the target y, and the window in the log is the mean of the last 200 values.
Training ran with seed 42, evaluation always with seed 1042, and for pairs the seed is the pair number.

And separately about the terminal transition: at done = 1 the target is computed without the second
term, y = r, otherwise γ·max Q(s′, ·) would substitute the estimate of a position that no longer
exists.

### Monte Carlo versus TD: γ = 0.99

Why not wait for the end of the game, as Monte Carlo does? A game is dozens of moves, the reward
arrives at the very end; Monte Carlo gets one final return per episode, and it can be used to update all visited states. TD allows the estimate to be updated at every step:
we received a reward, added the estimate of the next position — and corrected at once.

The price for frequency is bootstrapping: the target is computed by the same net, so the error can run
away along a long chain of moves. Here γ = 0.99 works: in saper it was one, because the episode is short
and there is nothing to discount; in chess a slightly shortened horizon is one more insurance of
stability, in the same row with the buffer and the target net. In numbers: the discount horizon at
γ = 0.99 is 1 / (1 − γ) = 100 plies, about half of the average game of the checkpoint (214.3) — that is
what “slightly shortened” means.

## Let us train: a hundred games and an honest frame

Then — hands on, every pair on its own laptop. And the session began with a show: before any
explanations — a bet and a recorded game of the 10 000 checkpoint against a random player: 396 plies, a
draw, about 26 seconds at four frames per ply and 60 frames per second. One game is not statistics; the full ladder is below. Every pair received a number — that is its seed:
training is random, and the seed fixes the randomness within one machine (on different laptops the
trajectories will diverge even with the same seed — that is expected).

A hundred training games — about 144 seconds, two hundred — 299 seconds (1.44 and 1.50 seconds per
game on the reference machine under Linux with 10 threads; on the first machine under Windows with
12 threads — 1.16 seconds per game). A thousand — 1 157 seconds, almost twenty minutes, so a thousand
is already homework, not a class. How much to train at all: 10 000 games at home, 100 000 overnight in
Colab; how much you personally need is visible on the curve, not in promises.

The first reference point is the zero net, still untrained, against a random player: 29 wins, 53 draws,
18 losses over a hundred games, 29.0 % wins (55.5 % if draws count as half a point), 3.7 seconds. The
number is the same for everyone, and that is not a coincidence: the evaluation seed is fixed and the
zero net is deterministic. Concretely, the zero net always opens with b1c3 (the first legal move by
index) and then shuffles pieces just as mechanically — that is what “a strategy without knowledge”
means. The tie-break rule is part of the protocol, like the seed: another rule would give another
number.

### The ladder: 29.0 % → 4.4 % → 6.4 %

Next comes the honest frame, so that nobody expects a miracle from a hundred games.

| Training | Wins / draws / losses | Wins | With draws as half a point |
|----------|-----------------------|------|----------------------------|
| zero net | 29 / 53 / 18 (100 games) | 29.0 % | 55.5 % |
| 1 000 games | 44 / 666 / 290 | 4.4 % | 37.7 % |
| 10 000 games | 64 / 700 / 236 | 6.4 % | 41.4 % |

![The win rate ladder 29 % → 4.4 % → 6.4 % and the loss curve with the break at game 3 020](/img/course/rl/s8-ladder-loss.png)

*Figure (labels in Russian): on the left — wins under one protocol (bars) and points with draws as half
a point (line); on the right — loss by game on a log scale, the break coincides with the joint of two
training sessions.*

It reads unusually: the trained net still plays worse than the zero one. This is not a failure but the
price of the start: we broke the ready deterministic strategy “first legal” and are building our own.
Ten thousand out of a hundred thousand is a tenth of the schedule, epsilon in training at this checkpoint is still 0.27 (it is zero at evaluation, but the quality of what
has been learnt depends on how much exploration the training went through). A caveat so as not to mix things up: that is the training ε (how much exploration had been
covered by the moment of saving), not the evaluation ε — evaluation games are always played greedily,
at ε = 0. Seventy percent of draws is “not losing”; quality can grow with the volume of training. And do not confuse two
things. The trained net is below the zero net. An additional theoretical reference point is given by the pair
“random against random”: for two identical random strategies with alternating sides the expected result, by
symmetry, is 50 % of points. The net after 10 000 games has 41.4 %, so it has not yet passed this reference
either. The exact empirical result of such a pair is not recorded in the protocols of sessions seven and
eight; if desired, it can be obtained in a separate experiment with seed 1042 and the rules of `env.py`. So “below” is literal: we broke a ready strategy and
are building our own, and at a tenth of the schedule it is below both the zero net and the theoretical
reference of 50 % of points. The zero net remains an awkward but legitimate reference point.

### The loss curve and the jump at 3 020

Loss is the average of the last two hundred training steps; with game lengths above two hundred plies
that is about one game, so the curve is noisy and must be read as a trend. The points taken from the run:

| Game | loss (window of 200 steps) | What it is |
|------|----------------------------|------------|
| 10 | 0.034 | starting estimates |
| 250 | 2.5707 | the hump: the net leaves the start |
| 1 000 | 0.4596 | after the hump |
| 3 020 | 0.0150 | the minimum of the run |
| 3 030 | 0.0225 | growth begins |
| 3 200 | 0.1 | first threshold |
| 6 710 | 1.0 | second threshold |
| 9 220 | 15.4072 | the maximum |
| 10 000 | 8.3146 | the end of the run |

In your own class runs (a hundred or two hundred games) the window at the end is 0.69–0.91 — such
growth is expected, it is not a breakdown.

Then comes the most uncomfortable and most interesting part. On a long run the window minimum is 0.0150
at game 3 020; already at 3 030 it grows, the threshold 0.1 is passed at 3 200, the threshold 1 — at
6 710, the maximum 15.4072 at 9 220, and by ten thousand a fall to 8.3146. Game lengths fall at the same
time (238.8 at the minimum against 214.3 at the end), epsilon fades monotonically, without a jump:
0.2912 at the minimum and 0.2710 at the end. In the first thousand games the lengths stay within
213–278 plies without a trend — the decline starts later. So it
is not about epsilon and not about the net “unlearning”: loss is what the net learns, not how well it
plays.

And the cause we honestly do not know. The break coincided with the joint of two training sessions: the
second continued the first from saved weights, and the logs diverge exactly from game 3 010. A
coincidence in time is not a proven cause. Two hypotheses and two checks: an uninterrupted run of ten
thousand without stopping (compare the shape of the curve) and a drift of the Q scale (replay the saves
at 3 000, 6 000, 8 000 and 10 000, logging the maximum absolute Q on the same positions). Both
hypotheses are open — this is exactly a topic for extra research, for example in the lab report,
if you want to go deeper.

And a separate fact about the seed: it does not carry a trajectory between machines. The same game on
two machines gave loss 0.034 against 0.035 and a length of 228 against 198. On one machine it is
reproducible, on different ones — not. That is why the report states the seed and the machine.

## Two duels: your own net and our 10,000

We played through the bridge — a window with a graphical board. It has two halves: the face draws the
board and the animations, there are no rules in it; the backend holds the position, validates moves and
answers for the net. An illegal click is simply not applied, and castling, en passant and promotion work
correctly by construction: after every ply the board is synchronised with the full position. Hence the
important point: the window is not a training environment. The environment is `env.py`, which we
assembled in the first block.

The first duel was every pair against its own net. What to look at was not the score but the character:
where the knight goes, what it takes, what it avoids. A hundred or two hundred games against a schedule
of a hundred thousand — the net is obviously weak, and that was said out loud.

The final was a volunteer at the projector against our checkpoint trained on 10 000 games: 64 wins, 700
draws and 236 losses over a thousand games against a random player, 6.4 % wins and 41.4 % by points. The
rule of the duel: up to the twentieth move or a clear advantage — then we stop and read the position
aloud: material, king safety, open files. Why is the final played against the common checkpoint and not
against a pair’s net? So that the outcome is the same for both groups and does not depend on chance: a
pair’s own net is a look at its character, not a duel for a win. The room is the navigator: a move is proposed aloud, the
person at the mouse decides.

It is not a grandmaster. But it does not drag the queen under attack and it takes a hanging pawn — this
is not a coincidence, these are learned values.

## What to take away

1. Everything the agent compares and learns from is numbers: comparison needs order, the TD error is
   arithmetic, and the check is a reproducible number under one protocol.
2. A value table is a dictionary “pair state-action → number”; it creates a record on the first visit
   and corrects it on a repeated one. So all its power is in repeats.
3. What is trained is saved the same way in meaning: the table with `pickle`, the weights of a net with
   `torch.save`. Memory is data: trained it, saved it, loaded it, play.
4. A net is layers of neurons: weighted sum, threshold, non-linearity. Depth is needed to layer
   features, and it is chosen for the task, not “as much as possible”.
5. Value can be predicted instead of stored: in the code that is one line, the rest of training did not
   change. DQN is Q-learning on three supports: the buffer, the target net, the ε schedule.
6. A net is a constant against an exponent: 54 600 parameters against $10^{47}$ positions. A table dies
   in chess not from memory but from the absence of repeats: 2 667 out of 376 431 — 0.7 %.
7. Loss is not a measure of playing strength. Look at them together: loss, game lengths and win rate on
   the same protocol.

If you want to go deeper than this page: Sutton and Barto, chapters 6 (TD) and 9 (function
approximation); the original DQN paper is Mnih et al., 2015 (“Human-level control through deep
reinforcement learning”); the move encoding and the general scheme — Silver et al., 2017 (AlphaZero).
The course follows the first two; the third is for those interested in how it looks at industrial scale.

## How to repeat the experiments at home

Nine steps, in order: each relies on the previous one. All you need is the archive `chess-pack-s8.zip` (it is also in the “Materials” panel at the bottom of the page) and three libraries.

**Step 1. Download the archive and install the dependencies.** Unpack the archive, go into the `chess_rl` folder and install the packages.

```bash
pip install torch chess numpy "pygame==2.6.1"
```

*Expected:* the installation finishes without errors. *Typical mistake:* `pip` from another Python (`python3 -m pip install …` is safer), or no permissions — then use a virtual environment: `python3 -m venv .venv && source .venv/bin/activate` (Windows: `.venv\Scripts\activate`).

**Step 2. Run the selftest.** One command that checks the environment, the net, the buffer and the export.

```bash
python chess_rl.py --selftest
```

*Expected:* lines `[1]`…`[5]` and `ok` at the end. *Typical mistake:* `ModuleNotFoundError: chess` or `torch` — go back to step 1; `assert legal moves at the start 20` — `env.py` is broken, take the file from the archive again.

**Step 3. Check the 20 legal opening moves and the action encoding.** The same selftest does it: item `[1]` prints “20 legal moves” and the observation shape `(14, 8, 8)`, item `[2]` runs the roundtrip “move → index → the same move” over the legal moves of several positions, including en passant and promotions.

```bash
python chess_rl.py --selftest | head -5
```

*Expected:* `[1] starting position: 20 legal moves, observation (14, 8, 8)`; `[2] encoding 4672 = 64x73: roundtrip …`. *Typical mistake:* the roundtrip fails — someone edited `move_to_index`/`index_to_move` in `env.py`; restore the original.

**Step 4. Evaluate the zero net.** The baseline: an untrained net against a random player.

```bash
python chess_rl.py --eval
```

*Expected:* about 29 % wins and 55.5 % of points counting draws as half a point over 100 games at seed 1042; the net is deterministic and always opens `b1c3`. *Typical mistake:* very different numbers — check that no checkpoint was loaded (there must be none for the zero net) and that `--games` was not changed.

**Step 5. Train your own net on 100–200 games.** A hundred games take about 144 seconds on the reference machine.

```bash
python chess_rl.py --train --episodes 100 --checkpoint-every 100 --seed 7
```

*Expected:* `runs/checkpoint_00100.pt` appears, the log records the seed and the machine. *Typical mistake:* training takes hours — you are on a slow laptop (see the warning below) or forgot `--episodes`.

**Step 6. Evaluate your net and compare it with the baseline.**

```bash
python chess_rl.py --eval --checkpoint runs/checkpoint_00100.pt --games 100
```

*Expected:* the number of wins, points and the time. **Important:** after a short training the win rate will almost certainly be **worse** than the zero net (in the session: 4.4 % after 1 000 games and 6.4 % after 10 000 against 29.0 % for the zero net). This is not a breakage: we broke the deterministic “first legal” strategy and are building our own, and ten thousand games are a tenth of the schedule. *Typical mistake:* comparing runs with different numbers of games or different seeds — only the same protocol is comparable (100 games, seed 1042, colours alternate, ε = 0).

**Step 7. Run the repeat counter.** It shows why a table does not work in chess.

```bash
python count_repeats8.py --games 50 --seed 1042
```

*Expected:* about 376 431 meetings of “position, move” pairs, 373 764 unique, 2 667 repeats (0.7 %). *Typical mistake:* too few games — there will be even fewer repeats; the picture does not change, but the numbers will not match the protocol.

**Step 8. Play through the GUI or ASCII.** The duel window needs `pygame`; in Colab there is no window — play in text.

```bash
python duel_gui8.py --duel
python duel_gui8.py --duel --checkpoint chess_rl/runs/checkpoint_00100.pt
python chess_rl/chess_rl.py --vs --checkpoint chess_rl/runs/checkpoint_00100.pt
```

*Expected:* a window with the board opens, an illegal click is not applied; in ASCII the moves are typed. *Typical mistake:* `pygame` does not install on Python 3.13 — use 3.11/3.12 or play in ASCII.

**Step 9. Optional: the loss jump and weight export.** The first is research (two hypotheses below, in the self-check section), the second is an extra opportunity, not a part of the assessed lab.

```bash
python chess_rl.py --export
```

*Expected:* the file `weights.bin`; it can be read in the C interface — matrix multiplication, `relu`, the legal mask, `argmax`. *Typical mistake:* mixing up the order of the weights (it is defined in `network.py`) — then C and Python give different answers on the same position.

> **Two warnings, so you do not look for a mistake where there is none.** A short training can **worsen** the win rate — that is expected (step 6). And on another computer the numbers can differ even with the same seed: the trajectory depends on the machine and the threads. In the session the same game on two machines gave loss 0.034 versus 0.035 and length 228 versus 198; on one machine it reproduces, on different ones it does not. That is why the report records the seed **and** the machine.

## Students’ questions and answers

Here are the questions that were discussed in the session and after it: some come from the preparation list for the class (it was made for specific slides), some from the review of this page after the session. **I do not have the full list of questions from the room and the chat** — if any are left unanswered, send them and I will add them with an answer or an honest status.

| Question | Answer | Details |
|---|---|---|
| Why 73 planes and not simply “from — to”? | “From-to” plus an extension for promotions is possible. Planes are the AlphaZero standard: one format covers all moves without special cases: 56 sliding + 8 knight + 9 promotion. | [Actions: 4 672 = 64 × 73 and the mask](#actions-4-672-64-73-and-the-mask) |
| Why γ = 0.99 if saper had 1? | In saper the episode is short, there is nothing to discount. In chess games are long, and the target for Q is computed by the same net (bootstrapping): a slightly shortened horizon does not let the error run away along long chains. It is one more stability safeguard, next to the buffer and the target net. | [The TD formula and three supports](#the-td-formula-and-three-supports) |
| Did training make the net worse than random? | By clean wins — 6.4 % after 10 000 games, by points — 41.4 %, while the zero net has 29.0 % and 55.5 %. But 10 000 is a tenth of the schedule, and the training ε is still 0.27: we broke a ready deterministic strategy and are building our own. 70 % of draws means “not losing”; quality can grow with the volume of training. | [The ladder: 29.0 % → 4.4 % → 6.4 %](#the-ladder-290-44-64) |
| Why a buffer, can we not learn at once? | Consecutive moves are correlated: the net would learn one sequence, not the game. The buffer and random batches break that link. | [The TD formula and three supports](#the-td-formula-and-three-supports) |
| Will a GPU speed it up a lot? | We did not measure it for our net and will not promise: 54 600 parameters, both runs of the session went on the CPU. A GPU card pays off on bigger nets and data. **There is no definite answer yet** — measure it on your machine and put it in the report: that is an honest research line. | [Where to compute: CPU, GPU, Colab](#where-to-compute-cpu-gpu-colab) |
| Is PyTorch mandatory? And how to save what is trained? | No: even NumPy by hand — the criterion is one, wins. Saving is not a dogma: `pickle` for the Q table, `torch.save` for weights; the memory of a net is in the weights, hence the weights file. | [Saving what is trained](#saving-what-is-trained-the-table-goes-into-a-file), [Weights are the memory](#weights-are-the-memory) |
| How long to train, and will we make it? | 100 games — about 144 s, 200 — 299 s on the reference machine; 1 000 — 1 157 s, almost twenty minutes, so a thousand is homework. **Caveat:** the ×1–×5 estimate for student laptops was not measured in class — it is a hypothesis, not a fact. | [Let us train](#let-us-train-a-hundred-games-and-an-honest-frame) |
| Can I play against my own net at home? | Yes: the archive and the bridge give both your net and our 10 000 checkpoint; the commands are in step 8. | [How to repeat the experiments at home](#how-to-repeat-the-experiments-at-home) |
| Is the GUI an RL environment? | No: the window has neither rules nor reward; the rules and the net live in the backend (`python-chess` + `chess_rl`), an illegal click is simply not applied. Our environment is `env.py`. | [Two duels](#two-duels-your-own-net-and-our-10000) |
| Why 29 % for the zero net and why exactly the same number for the neighbour? | With equal Q the first legal move by index is chosen — that is already a fixed strategy, and a random opponent sometimes destroys itself. The number is reproducible: seed 1042 and a deterministic zero net. | [The ladder: 29.0 % → 4.4 % → 6.4 %](#the-ladder-290-44-64) |
| Why does the same seed not give the same trajectory on different machines? | Threads, the order of operations and the hardware affect floating-point arithmetic: on one machine it reproduces, on different ones it does not. That is why the log records the seed and the machine. | [The loss curve and the jump at 3 020](#the-loss-curve-and-the-jump-at-3-020) |
| What exactly do the 0.7 % repeats show? | That a table cannot learn in chess: TD changes the estimate of a pair on a repeated visit, and a repeat is rare. From this one **cannot** conclude that “a table is useless in general”: tic-tac-toe has 765 positions and many repeats, and there the table converges. | [No repeats: 0.7 %](#no-repeats-07) |
| Does a loss jump mean training is broken? | No. Loss is not a measure of playing strength: what grows may be the scale of Q itself, not the error of skill. The cause of the jump is unknown: it coincided with the junction of two training sessions, but coincidence is not a cause. Two hypotheses and a way to check are in the tasks. | [The loss curve and the jump at 3 020](#the-loss-curve-and-the-jump-at-3-020) |

## Self-check tasks

Nine tasks with answers are in the **[“Questions”](#questions)** panel below this page: they cover the price of prediction, the 73-plane encoding, the mask, γ, the three supports, 29 % for the zero net, the fall of the win rate, the death of the table and the loss jump. Read a question, answer it yourself, then open the answer: if your answer differs, follow the link in the text back to the explanation rather than to the ready wording.

**Open research — there is no correct answer here.** These are not tasks with an answer at the end, but work for the report:

1. **Why did the loss jump coincide with the junction of sessions?** Check: an uninterrupted run of 10 000 games and a comparison of the shape of the curve with what was seen.
2. **Does the scale of Q drift?** Check: replay the checkpoints at 3 000, 6 000, 8 000 and 10 000 games, logging the maximum absolute value of Q on the same positions.

## Further materials and research

This block is **extra**: it helps with similar tasks later and is not part of the mandatory volume.

- **Theory.** Sutton and Barto: chapter 6 (TD learning) and chapter 9 (function approximation) — the course follows them.
- **The original paper.** Mnih et al., 2015, “Human-level control through deep reinforcement learning” — where the buffer, the target net and the ε schedule come from.
- **Industrial scale.** Silver et al., 2017 (AlphaZero) — the same idea plus Monte Carlo tree search and orders of magnitude more parameters; useful so as not to confuse our training DQN with AlphaZero.
- **Tools.** PyTorch, NumPy, CPU, Mac, Colab — the criterion does not depend on the tool; the reference size of the net in the lab is of the order of hundreds of parameters, and NumPy is enough. The internals of neural networks, layers and the choice of where to compute are in the [extra section](#extra-what-a-neural-network-is).
- **Graphics and the duel.** The bridge `duel_gui8.py`: the window draws the board, the rules and the net live in the backend; in Colab there is no window, only ASCII `--vs`.
- **Export to C.** `weights.bin` and a forward pass in pure C (matrix multiplication, `relu`, the mask, `argmax`) — an **extra opportunity, not a part of the assessed lab**: interesting, but it adds no points and is not required.
- All files, the decks of both groups and the webinar recording are in the **[“Materials”](#materials)** panel at the bottom of the page.

## The link to lab 1

In the session lab 1 was handed out: a net instead of a table on tic-tac-toe 3 × 3. **The current statement, the file set, the criterion and the deadlines are on the [lab 1 page](/en/students/mai/rl/labs/01-krestiki-noliki/)**; here is only what links it to the session.

- **Tabular TD(0) is the mandatory part of the work:** a table of values, TD(0) from self-play experience, canonisation over the eight symmetries, tuning of α and ε.
- **A net instead of a table is an optional bonus track** in the same set: the same game, the value is predicted by a net, the criterion is at least 90 % wins against a random player over 1 000 games, seed 1042, the side alternates, the agent plays greedily (ε = 0).
- **Current deadlines:** submission by **08.12.2026**, a retake until the end of **13.12.2026**.

Three pitfalls from the session that save an evening: a transition with a mask of minus infinities must not go into the buffer (`−∞ · 0` gives `NaN`, and `max` over an empty list fails), so for a terminal transition the target is computed as `y = r`; the first 1 000 steps only collect transitions, otherwise the first batches are almost identical; the files are read in the order `env.py → network.py → replay.py → agent.py`.

> **History, not current conditions.** In the session itself the deadlines were announced differently: group М80-203СВ-25 — by 01.12.2026, group М80-202СВ-25 — by 04.12.2026, a retake — by 15.12.2026 (group 1) and 18.12.2026 (group 2). Those dates are replaced by the current ones above; the old ones remain only as a record of what was said in the room.

What comes next: table → net (this work) → critic, “actor–critic” — a bonus file and five minutes in the summary of session nine → Gymnasium and production frameworks in session twelve. The debrief of the exit question opens session nine. This page covers two exam questions: 22 (function approximation with neural nets) and 17 (Monte Carlo versus TD).
