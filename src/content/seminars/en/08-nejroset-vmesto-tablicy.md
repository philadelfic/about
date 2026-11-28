---
number: 8
title: "A net instead of a table: DQN on chess"
summary: "A session about a replacement: value stops being stored and starts being predicted. We started with the table — how it is built inside, how the agent comes for an estimate and how it writes changes, how a trained table is saved into a file (pickle) and why for a net people save weights, not examples (torch.save, a checkpoint). Then a talk about a neural network in general: a neuron as a weighted sum with a threshold, a layer and a perceptron, why depth is needed, how the number of layers is chosen. Then we weighed the tables of three games against 54 600 parameters of a net (saper 64 923 pairs, tic-tac-toe 5 478 positions, chess of the order of 10⁴⁷) and counted the main number of the session: out of 376 431 pairs “position, move” in 50 random games only 2 667 repeated, that is 0.7 %. A table dies in chess not from memory but from the absence of repeats. We assembled the MDP of chess from env.py — state 8 × 8 × 14, actions 4 672 = 64 × 73 with a mask, reward +1 / −1 / 0 and −0.005 per move, two early-exit rules — and replaced one line: it was self.table[(s, a)], it became self.net(state_tensor). What was added are the three supports of DQN: a buffer of 100 000 steps, a target net copied every 500 steps, ε from 0.3 to 0.01. Every pair trained its own net for 100 games (about 144 seconds), played against its own net and against ours — trained on 10 000 games, 64 wins and 700 draws out of 1 000 against a random player — and received the lab: a net on tic-tac-toe, no fewer than 90 % wins over 1 000 games."
date: "24.11.2026 · 28.11.2026"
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
    text: "A table remembers, a net predicts. Name the three prices we pay for that replacement and explain why in chess this replacement is not “more convenient” but the only way out."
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
    answer: "Loss is what the net learns, win rate is volume. We broke a ready deterministic strategy “first legal” and are building our own: at ten thousand that is a tenth of the schedule of a hundred thousand, ε is still 0.27. Seventy percent of draws at the ten-thousand checkpoint means “not losing”, while “winning” comes with volume. Comparisons between runs must use the same protocol: one thousand evaluation games, seed 1042, ε = 0, colours alternating."
  - title: "Task 8. Why the table dies not from memory"
    text: "The repeat counter over 50 random games: 376 431 encounters of pairs “position, move”, 373 764 unique, 2 667 repeats — 0.7 %. The starting position was met 50 times, the second most visited — 6. What follows for the tabular method?"
    answer: "That it has nothing to remember. The TD update changes the estimate of a pair on a repeated visit, and a repeat is a rarity: in the middle of a game, on plies twenty to thirty-nine, the whole sample had 36 repeats. Memory would be enough — repeats are not, and as the number of games grows they grow slower than the number of encounters: new positions in chess never end. That is why in chess what is left is predicting, not storing."
  - title: "Task 9. The loss jump: what we know and what we do not"
    text: "The window minimum is 0.0150 at game 3 020, then growth to 15.4072 at 9 220 and a fall to 8.3146 by ten thousand. Game lengths fall at the same time, ε fades monotonically, win rate grows slightly. What follows, and what stays unknown?"
    answer: "It follows that loss is not a measure of playing strength: what grows may be the scale of the Q estimates rather than an error about skill, and then “loss grew” does not mean “it got worse”. What is unknown is why: the break coincided with the joint of two training sessions (the second continued the first from a save), but coincidence is not a cause. Two testable hypotheses: the influence of continuing after a save — an uninterrupted run of ten thousand and a comparison of the shape of the curve; and a drift of the Q scale — replay the saves at 3 000, 6 000, 8 000 and 10 000, logging the maximum absolute Q on the same positions. This is a candidate for the lab report."
assignment:
  title: "Assignment: lab 1, the network track"
  text: "Build DQN in tic-tac-toe 3 × 3 with your own hands: only the environment env.py is ready, the rest (network, agent, train, eval, report) is written from scratch. The acceptance criterion is no fewer than 90 % wins against a random opponent over 1 000 games with a fixed seed; the report must contain a comparison line with the tabular solution of session seven. Any tool: PyTorch, NumPy, CPU, Colab."
  files:
    - title: "Technical specification: statement, criterion, studies, deadlines (MD)"
      href: "/files/course/rl/sem8/tz-laba-krestiki-setevoy-trek.md"
  due: "01.12.2026 (group 1) · 04.12.2026 (group 2)"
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
  - title: "Technical specification of the lab: the network track (MD, in Russian)"
    href: "/files/course/rl/sem8/tz-laba-krestiki-setevoy-trek.md"
  - title: "Deck of the session, group М80-203СВ-25 (24.11.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem8/s8-nejroset-vmesto-tablicy-gr-m80-203-24.11.2026.pptx"
  - title: "Deck of the session, group М80-202СВ-25 (28.11.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem8/s8-nejroset-vmesto-tablicy-gr-m80-202-28.11.2026.pptx"
---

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
ε-greedy strategy, the game stayed the same self-play; only the source of the Q number changed.

Below, the material is laid out as a ladder: first the table — how it is built and how it is saved;
then why it does not fit in chess; then a neural network in itself, without our task; and only then
our MDP, training and duels. So every next step rests on the previous one.

And the honest frame we kept through the whole training block: we teach a principle, we do not build a
champion. This is not AlphaZero — the same principle plus a Monte Carlo tree search and orders of
magnitude more parameters.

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
`torch.save`: a file `checkpoint_NNNNN.pt` with the weights, the state of the optimiser and step
counters. The ten-thousand-game checkpoint weighs 886 217 bytes — less than a megabyte.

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

If we had hit a mine with α = 0.9: `0 + 0.9 · (−1 − 0) = −0.9`. A small α moves the estimate by a
step, a large one almost rewrites it with the last episode.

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
spreadsheet; pairs “position, move” — 16 167, 3 307 after symmetries. In chess there are of the order
of $10^{47}$ positions — this is the Shannon estimate, and these are positions, not games: there are
even more “position, move” pairs.

### No repeats: 0.7 %

A table learns like this: a pair came — we wrote it down; came again — we corrected it. So everything
rests on repeats. We counted them.

Fifty random games, a fixed seed. Positions: 16 944 encounters, 16 798 unique — 146 extra repeats.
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
a position twice, there is nothing to remember, what is left is predicting.

Hence the point the whole session was built around: sometimes, apart from a neural net, there is no way
to learn at all. Not “more convenient” — there is no other way. A net is not smarter than a table; it
covers what a table cannot even store. We pay with accuracy and get coverage.

## What a neural network is

Now — about the net itself, without chess and without our task. What this beast is, what it is made of
and why its “memory” is saved into a file.

### A neuron: weighted sum and threshold

A single neuron is a very simple thing. It has inputs: it receives numbers. Every input has its own
weight, a number that says how important this input is. The neuron multiplies every input by its
weight, sums everything, adds a bias and passes the result through a non-linearity:

$$
a = \mathrm{relu}\Big(\sum_i w_i x_i + b\Big)
$$

The non-linearity `relu` is simply “replace the negative with zero”: if the total signal is negative,
the neuron stays silent; if positive, it answers with it.

The meaning is exactly what it sounds like: a weighted vote. One input pulls the answer up, another
down, the weight decides whose voice is louder. And the weights and the bias are what training
adjusts; before training they are random, and the neuron “votes” at random.

### Layer, perceptron, depth

Neurons are assembled into layers. A layer is many neurons looking at the same inputs, but each with
its own weights: one catches one pattern, another another one.

A single layer is a perceptron, the very first and most famous model. It can only draw a straight
border: “if the sum is above the threshold — yes, otherwise no”. That is not enough: the classic
example is “exclusive or”, where the answer is “yes” only when exactly one of the two inputs equals
one; a single line does not separate it, and the perceptron stops there.

Two or more layers fix that trouble: the first layer builds simple features from the inputs, the second
— combinations of those features, the third — combinations of combinations. That is the meaning of
depth: not “remember all combinations” but layer features on top of each other. For a board it looks
like this: the first layer sees “there is a piece on this cell”, the second — “the knight stands on the
edge”, the third — “the knight is on the edge and under attack”.

### How many layers are needed

The rule is simple: as many as are needed to express the dependency — and no more. Every extra layer
costs computation and data, and the gain is not guaranteed: a too deep net on a small task will simply
remember the examples and unlearn to generalise.

In practice the number of layers is chosen by experience, not by a formula: one starts small, looks at
the loss and at the quality, adds one at a time and watches whether the gain pays off. The width of a
layer is the same story.

Our net is consciously small: two convolutions and two fully connected layers, 54 600 parameters
(2 032 + 2 320 + 8 200 + 42 048). A convolution is a layer that looks at a small window of the board
(three by three) and does it identically across the board: that way the knowledge “what a piece on a
cell means” is carried from cell to cell, and fewer parameters are needed. Both runs of the session
went on the CPU — this net is enough.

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

Now our task. The environment for training is an MDP, and we assembled it for chess right in the code:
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
| 13 | castling rights | one number per board: 1.0 / 0.5 / 0.25 / 0.125 |

The result is a tensor 8 × 8 × 14 — 896 numbers per position. And immediately the second question,
more important than the first: what is missing from these fourteen channels that the position does
have? En passant — missing. The history of moves — missing too: the net does not know how we got here.
An honest caveat, familiar from session seven: like the picture in saper, the tensor does not define
everything.

### Actions: 4 672 = 64 × 73 and the mask

The output of the net is 4 672 numbers: sixty-four cells “from” times 73 ways to move. The
seventy-three fall into three parts: 56 sliding moves (eight directions times seven distances), 8
knight moves, 9 promotions (three directions times three pieces). One format covers all moves without
special cases — the same encoding as in AlphaZero.

There are twenty legal moves in the starting position and thousands of outputs. Everything illegal is
muted with minus infinity so that the choice never falls on a forbidden move. And it is muted twice —
when choosing a move and in the TD target: without the mask in the target, the maximum over the next
position takes an impossible move and the target drags the estimates the wrong way.

### Reward and two early exits

The reward is simple: plus one for a win, minus one for a loss, zero for a draw and minus 0.005 for
each own move. The penalty per move is not a punishment but a hint: a shorter game means a faster
signal.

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

The training target is read term by term: the reward plus gamma times the best Q of the next position
over legal moves.

$$
y = r + \gamma \cdot \max_{a' \in \text{legal}} Q_{\text{target}}(s', a')
$$

The step is the same bracket “expected minus received”, only now “expected” is computed by the net, not
by a dictionary:

$$
Q(s,a) \leftarrow Q(s,a) + \alpha\,\big(y - Q(s,a)\big)
$$

Without three supports training does not converge. The first is the experience buffer of the last
hundred thousand steps: without it consecutive moves are correlated and the net learns one path, not
the game. The second is the target net, a frozen copy of the weights rewritten every five hundred
steps: without it the target is computed by the same net we are editing and runs away at every step.
The third is the epsilon schedule from 0.3 to 0.01: without it training is either always at random or
always greedy.

### Monte Carlo versus TD: γ = 0.99

Why not wait for the end of the game, as Monte Carlo does? A game is dozens of moves, the reward
arrives at the very end; Monte Carlo would get one training signal per game. TD learns at every step:
we received a reward, added the estimate of the next position — and corrected at once.

The price for frequency is bootstrapping: the target is computed by the same net, so the error can run
away along a long chain of moves. Here γ = 0.99 works: in saper it was one, because the episode is short
and there is nothing to discount; in chess a slightly shortened horizon is one more insurance of
stability, in the same row with the buffer and the target net.

## Let us train: a hundred games and an honest frame

Then — hands on, every pair on its own laptop. Every pair received a number — that is its seed:
training is random, and the seed fixes the randomness within one machine (on different laptops the
trajectories will diverge even with the same seed — that is expected).

A hundred training games — about 144 seconds, two hundred — 299 seconds. A thousand — 1 157 seconds,
almost twenty minutes, so a thousand is already homework, not a class.

The first reference point is the zero net, still untrained, against a random player: 29 wins, 53 draws,
18 losses over a hundred games, 29.0 % wins (55.5 % if draws count as half a point), 3.7 seconds. The
number is the same for everyone, and that is not a coincidence: the evaluation seed is fixed and the
zero net is deterministic.

### The ladder: 29.0 % → 4.4 % → 6.4 %

Next comes the honest frame, so that nobody expects a miracle from a hundred games.

| Training | Wins / draws / losses | Wins | With draws as half a point |
|----------|-----------------------|------|----------------------------|
| zero net | 29 / 53 / 18 (100 games) | 29.0 % | 55.5 % |
| 1 000 games | 44 / 666 / 290 | 4.4 % | 37.7 % |
| 10 000 games | 64 / 700 / 236 | 6.4 % | 41.4 % |

It reads unusually: the trained net still plays worse than the zero one. This is not a failure but the
price of the start: we broke the ready deterministic strategy “first legal” and are building our own.
Ten thousand out of a hundred thousand is a tenth of the schedule, epsilon at this checkpoint is still
0.27. Seventy percent of draws is “not losing”; “winning” comes with volume.

### The loss curve and the jump at 3 020

Loss is the average of the last two hundred training steps; with game lengths above two hundred plies
that is about one game, so the curve is noisy and must be read as a trend. In the first hundreds of
games the window grows — the net moves away from its starting estimates: about 0.034 at game ten, a hump
of 2.5707 at two hundred and fifty, 0.4596 at a thousand. In your own class runs (a hundred or two
hundred games) the window at the end is 0.69–0.91 — such growth is expected, it is not a breakdown.

Then comes the most uncomfortable and most interesting part. On a long run the window minimum is 0.0150
at game 3 020; already at 3 030 it grows, the threshold 0.1 is passed at 3 200, the threshold 1 — at
6 710, the maximum 15.4072 at 9 220, and by ten thousand a fall to 8.3146. Game lengths fall at the same
time (238.8 at the minimum against 214.3 at the end), epsilon fades monotonically, without a jump. So it
is not about epsilon and not about the net “unlearning”: loss is what the net learns, not how well it
plays.

And the cause we honestly do not know. The break coincided with the joint of two training sessions: the
second continued the first from saved weights, and the logs diverge exactly from game 3 010. A
coincidence in time is not a proven cause. Two hypotheses and two checks: an uninterrupted run of ten
thousand without stopping (compare the shape of the curve) and a drift of the Q scale (replay the saves
at 3 000, 6 000, 8 000 and 10 000, logging the maximum absolute Q on the same positions). Both
hypotheses are open — this is exactly the work for the lab report.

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
aloud: material, king safety, open files. The room is the navigator: a move is proposed aloud, the
person at the mouse decides.

It is not a grandmaster. But it does not drag the queen under attack and it takes a hanging pawn — this
is not a coincidence, these are learned values.

## The lab: a net on tic-tac-toe

In class the net was assembled on chess — in the lab you assemble it yourself on tic-tac-toe 3 × 3.
Only the environment `env.py` is ready: the board, a move, a win on eight lines, a draw, rendering. The
rest — `network.py`, `agent.py`, `train.py`, `eval.py`, `report.md` — is written from scratch, with no
gaps with options. The order of work from the class is the model: environment, training, evaluation.

The acceptance criterion is one: no fewer than 90 % wins against a random opponent over 1 000 games,
seed 1042, the side of the agent alternating, the agent playing greedily. Your `eval.py` with this seed
must reproduce the stated number.

Mandatory studies: a learning curve with at least five points; a comparison with the tabular solution of
session seven by the same protocol (this is the mandatory baseline — the report must contain the row you
compare the net with); one hyperparameter of your choice — before and after, two curves on one plot.
Training a net is stochastic, so no fewer than three runs, and the report gives the median.

Any tool is fine: PyTorch, NumPy, CPU, Mac, Colab. The criterion does not depend on the tool. A bonus for
the brave — export the weights to `weights.bin` and do the forward pass in pure C: multiply by the
matrix, relu, mask the legal moves, argmax over the first maximum.

The deadline is before session nine: group М80-203СВ-25 — 01.12.2026, group М80-202СВ-25 — 04.12.2026.
One retake — before session eleven. Questions about submission are better asked now than at the
deadline.

## What to take away

1. A value table is a dictionary “pair state-action → number”; it creates a record on the first visit
   and corrects it on a repeated one. So all its power is in repeats.
2. What is trained is saved the same way in meaning: the table with `pickle`, the weights of a net with
   `torch.save`. Memory is data: trained it, saved it, loaded it, play.
3. A net is layers of neurons: weighted sum, threshold, non-linearity. Depth is needed to layer
   features, and it is chosen for the task, not “as much as possible”.
4. Value can be predicted instead of stored: in the code that is one line, the rest of training did not
   change. DQN is Q-learning on three supports: the buffer, the target net, the ε schedule.
5. A net is a constant against an exponent: 54 600 parameters against $10^{47}$ positions. A table dies
   in chess not from memory but from the absence of repeats: 2 667 out of 376 431 — 0.7 %.
6. Loss is not a measure of playing strength. Look at them together: loss, game lengths and win rate on
   the same protocol.

## How to repeat it at home

The code and the duel are in the archive `chess-pack-s8.zip`: inside are `chess_rl/`, the graphical
board, the bridge `duel_gui8.py` and a copy of the 10 000-game checkpoint. Install everything at once —
three libraries and the duel window:

```bash
pip install torch chess numpy "pygame==2.6.1"
```

The first command is the same for everyone — a self-test of the pack, we expect `ok`:

```bash
python chess_rl.py --selftest
```

Then training your own net and evaluation:

```bash
python chess_rl.py --train --episodes 100 --checkpoint-every 100 --seed 7
python chess_rl.py --eval
python chess_rl.py --eval --checkpoint runs/checkpoint_00100.pt --games 100
```

The repeat counter on your own numbers:

```bash
python count_repeats8.py --games 50 --seed 1042
```

Duels: against our net — with no arguments (the 10 000 checkpoint is taken by default), against your own
— point to your checkpoint; in Colab there is no window, so we play in text:

```bash
python duel_gui8.py --duel
python duel_gui8.py --duel --checkpoint chess_rl/runs/checkpoint_00100.pt
python chess_rl/chess_rl.py --vs --checkpoint chess_rl/runs/checkpoint_00100.pt
```

Details are in the “README-duel” next to the archive: installation on Windows, Mac and Colab, the modes
`--no-animation` and `--color black`, and what to do if the bridge does not start.
