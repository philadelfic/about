---
number: 9
title: "Where the knowledge of an agent lives: a table or a net?"
summary: "A conceptual session about where the knowledge of an agent physically lives. A table stores explicit values under the key “state — action”: reading is a search for a record, an update is a move of one record towards the TD target. A net stores shared weights θ: reading is a forward pass over the input, an update is a step over the weights, and through the shared weights the estimates of other states can shift too. The price of representation: in tic-tac-toe there are 5 478 reachable positions (765 after symmetries) and no more than 627 non-final records in the table, against 54 600 weights of the chess net; and in chess, 376 431 occurrences of “position — move” pairs included only 2 667 repeat visits (0.7 %) — a table has nothing to learn from. We went through one symbolic TD transition (s, a, r, s′), took apart five misconceptions — from “a net is a big table” to “generalisation is always useful” — and on the same transition introduced two roles: a critic, which evaluates actions through Q(s, a), and an actor with a policy π(a|s). No code was run in the session: we worked with questions in pairs and with diagrams; the exit question is why one TD update changes one record in the table, and in a net — the estimates of many states."
date: "01.12.2026 · 04.12.2026"
covered:
  - "Opened with the bridge from session eight: there we had already answered why chess needs a net, here we worked out how exactly a table and a net store and read values"
  - "Posed the main question of the session: what exactly changes at training — one record in the table or the shared weights of a function"
  - "Took apart storage: in a table — an explicit record under the key “state, move”, in a net — shared weights through which the estimate is computed"
  - "Compared reading: a table looks up the key, a net makes a forward pass; the table has no record for an unfamiliar key, while the net will produce a number for any input — but that does not mean the number is correct"
  - "Went through the snake game: the food moved — for the table that is a new key, for the net a new input of the same function; shared weights are both the source of generalisation and the cause of interference"
  - "Counted the price of representation: 5 478 reachable positions in tic-tac-toe, 765 after symmetries, at most 627 non-final records in the table, against 54 600 weights of the chess net"
  - "Worked in pairs on the four questions of slide 16: where the value is stored, what happens with a new state, why a net can generalise, how the experience buffer differs from the weights"
  - "Assembled a comparison diagram in two columns: storage, reading, a new state, an update and the side effect — the table has none, in the net other estimates shift"
  - "Went through one symbolic TD transition (s, a, r, s′): the table moves one record towards the TD target, the net — with a step over the weights θ; memorised the phrase “the same idea of TD learning does not mean the same way of storing and updating value”"
  - "Took apart five misconceptions: a net is not a big table, a buffer is not knowledge, an answer on a new state is not a guarantee of correctness, generalisation is not always a benefit, the TD idea is shared"
  - "On the same transition introduced the actor and the critic: the critic evaluates a move through Q(s, a), the actor holds the preferences π(a|s), the TD error trains both; in ordinary Q-learning there is no separately trained actor"
  - "Closed with the exit question: why does one TD update change one record in the table, and in a net — the estimates of many states"
tasks:
  - title: "Task 1. Where is the value stored?"
    text: "You are given a pair (s, a). Imagine the table is opened and you look inside the net: what lies there? The answer is two or three sentences in your own words and necessarily with an example: from tic-tac-toe, from the snake game or from the lab."
    answer: "In the table — an explicit record of the “state — action” pair: enter by the key, read the ready value. In the net — the shared weights θ: there is no separate value for a pair, the estimate is computed by a forward pass over the input. Example: in tic-tac-toe the pair “the position from the picture of the session — move to the centre” is one record of the table, while in the net it is a set of weights from which a number is computed."
  - title: "Task 2. What happens with a new state?"
    text: "A move is made, and a state appears that has never existed before. What will the table do with it? What will the net do with it?"
    answer: "The table looks up the new key and does not find it: no record — no value, the pair stays “unknown” until it appears in training. The net computes over the new input with the same function: it will always produce a number, but producing a number does not mean the number is correct."
  - title: "Task 3. Why can a net generalise?"
    text: "The net has never seen this state, yet it still produced estimates for its moves. Where does this ability come from, and what does it pay for itself with?"
    answer: "The estimate is computed by a function with shared weights: similar inputs pass through the same weights, and a regularity found on some states carries over to similar ones. But this is not a free benefit: an update of the weights on one input can worsen the estimates of others — the link works in both directions (interference)."
  - title: "Task 4. How does the experience buffer differ from the weights?"
    text: "Next to the net, in training, lives an experience buffer. The fourth question is the most important one: what exactly remains from training — and what of it is knowledge and what is raw material?"
    answer: "The buffer holds transitions — raw experience (s, a, r, s′) from which learning is yet to be extracted. The trained value function lives in the weights. The buffer can be thrown away — the trained agent stays the same; throw away the weights — and there is no agent. That is exactly why “the buffer is the knowledge of the net” is a misconception."
materials:
  - title: "Deck of the session, group М80-203СВ-25 (01.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem9/s9-tablica-ili-nejroset-gr-m80-203-01.12.2026.pptx"
  - title: "Deck of the session, group М80-202СВ-25 (04.12.2026) — PPTX, in Russian"
    href: "/files/course/rl/sem9/s9-tablica-ili-nejroset-gr-m80-202-04.12.2026.pptx"
  - title: "Question cards for pair work (MD, in Russian)"
    href: "/files/course/rl/sem9/kartochki-voprosy-dlya-par.md"
  - title: "Concepts: the terms of the course — index"
    href: "/en/students/mai/rl/terms/"
---

The session is conceptual: not a single run of code in ninety minutes. One question — where the
knowledge of an agent physically lives and what exactly changes at training. The page repeats the
walkthrough of the session; the slides it refers to are in the decks from the materials below.

## What we did in this session

The session ran in seven blocks: the bridge from session eight and the hook “where knowledge
lives”, storage and reading, four questions in pairs checked with the whole class, one symbolic
TD transition, the comparison and five misconceptions, actor–critic, the summary and the exit
question. We worked with questions and diagrams — that is exactly why this page has not a single
command and not a single run.

## The bridge from session eight: from “why” to “how”

In session eight we answered why chess needs a net: there are of the order of 10⁴⁷ positions, and
in fifty random games “position — move” pairs occurred 376 431 times, 373 764 of them unique — so
there were only 2 667 extra repeats (second and later visits), that is 0.7 % of all occurrences. A
table learns on a repeated visit of a pair, and there is almost no second visit.
The full numeric walkthrough is on [the page of session eight](/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/);
here it is the starting point.

The new question is “how”: how exactly a table and a net store values, how they read them and what
physically changes at one TD update. We already knew the “why”; without the “how”, replacing a
table with a net stays a trick, not a mechanism.

The running example of the session is a single tic-tac-toe position. The state `s` is the board
before the move, the action `a` is X in the centre, after the move there is the new state `s′`, and
the game is not final yet. We returned to this one position for the whole session: first we got an
estimate out of it in two ways — a lookup in the table and a pass through the net — and then walked
one step of training on it: how both the table and the net are updated by this position.

![The running example of the session: a tic-tac-toe board before the move; action a — X in the centre, after the move — state s′, the game is not final](/img/course/rl/s9-krestiki-state.png)

*The diagrams are clickable — click a picture to zoom in.*

## The table: knowledge is records

In a table the value lies explicitly: the pair “state, action” is a key, and behind it one number
`Q(s, a)`. Reading is a lookup by the key. If there is no record, there is no value: the table does
not “guess” — it honestly does not know what it has not seen.

In tic-tac-toe it looks like this: 5 478 reachable positions (final ones included), 765 after
symmetries. Only non-final positions go into the table, so it holds no more than 627 records. The
number is small exactly because the game is small: every record is a separate fact assembled from
experience.

How knowledge sits in the table and what one update does to it — on the diagram: the transition
hits one record and moves it towards the target, the neighbouring records are not touched.

![The table: before the update — the records Q(s₁, a₁), Q(s, a), Q(s₂, a₂); the TD transition (s, a, r, s′) with target y moves the record Q(s, a) — Q(s, a) + α·(y − Q(s, a)); the neighbouring records are not touched](/img/course/rl/s9-table-record.png)

## The net: knowledge is weights

In a net there is no separate value for a pair at all. The state goes in as an input, then a
forward pass through the shared weights θ, and at the output there are the estimates of the
actions. Knowledge is not records but the parameters of the function that computes those estimates.

Two consequences follow, and we stated them separately. First: the net will produce a number for
any input, including a state it has never seen — but producing a number does not mean the number
is correct. Second: similar inputs pass through the same weights, so a regularity carries over from
some states to others — this is both the source of generalisation and the cause of interference: an
update on one input can worsen the estimates of others.

How knowledge sits in the net and what one update does to it — on the diagram: a step over the
weights θ touches not one input but all of them at once, so the estimates of other states shift
too.

![The net: knowledge — the shared weights θ; the TD transition (s, a, r, s′) makes a step over the weights — through the shared weights the estimates s₁, s₂, s₃ can shift, and we do not choose in advance where](/img/course/rl/s9-net-weights.png)

The snake game makes the difference vivid: the food moved — and for the table that is a new key it
does not have, while for the net it is a new input of the very same function. The storage mechanism
does not change because of the “new position”.

![The position of the snake is a state: the food moved, for the agent that is a new state s′ and a new snake body](/img/course/rl/s9-snake-state.png)

Both paths to the estimate are on one diagram from the deck: on top the table (the key “s, a”
leads to a ready record), below the net (the input `x` and the weights θ lead to a computation).
The result is the same — the estimate `Q(s, a)` — but it lives in different places.

![Two paths to the estimate Q(s, a): a table — the key “s, a” and a record; a net — the input x, the weights θ and a computation](/img/course/rl/s9-two-paths.png)

## The price of representation: 627 records against 54 600 weights

The only numeric slide of the session is slide fourteen, “The price of representation”:

- tic-tac-toe: 5 478 reachable positions (final ones included), 765 after symmetries;
  “position, move” pairs over non-final positions — 16 167, 3 307 after symmetries;
- the tic-tac-toe table: only non-final positions, that is at most 627 records;
- the chess net of session eight (ChessNet): 54 600 parameters.

On the slide the comparison stands as one pair: **627 records against 54 600 weights**. Behind the
number stands the main conclusion of the slide: the size of the net does not depend on the number
of states. The board is bigger, there are more positions — and just as many weights. The table pays
with size: a record for every seen pair. The net pays with accuracy: one and the same function over
all inputs.

Why 627 records when there are 3 307 pairs. In the table of lab 1 the key is not the pair
“position — move” but the canonical position itself: what is stored is its value for the one who
moves. So there is one record per non-final position, at most 627; 3 307 is how many keys there
would be if the table kept every pair separately.

And a reminder from session eight: in chess the table runs not into memory but into repeats —
376 431 occurrences of “position — move” pairs include only 2 667 repeat visits (0.7 %). In a
small game the table fits and honestly learns on repeats; in a big one there are simply too many
new positions.

![The price of representation: a table — at most 627 records, one per position; a net — 54 600 shared weights](/img/course/rl/s9-price.png)

## One TD transition: what changes at training

The heart of the session is one symbolic transition: `s` — the state before the move, `a` — the
chosen action, `r` — the reward that arrived, `s′` — the state we ended up in. No numbers: what
matters is not “how much” but “what is done with it”.

![One symbolic transition s → a → r → s′: one TD target — the table updates a record, the net — the weights θ](/img/course/rl/s9-td-transition.png)

The goal of training is the same: move the estimate towards the TD target assembled from the
reward and the estimate of the next state. On slide 22 it looks like this:

$$
y = r + \gamma \cdot \max_{a'} Q(s', a')
$$

This target is called the TD target, and the difference between the target and the prediction is
the TD error: “got minus expected”. What the table and the net share is precisely the idea of
moving towards this target.

What differs is what the move is performed on:

- the table updates **one chosen record** `Q(s, a)` — neighbouring records are not touched, there
  is no side effect;
- the net makes a step over **the vector of weights θ** — and those weights take part in computing
  the estimates for many inputs, so after the update other predictions can shift too.

Both update lines, one under the other (α — the same learning step as in the tabular update):

$$
Q(s,a) \leftarrow Q(s,a) + \alpha \,\big(y - Q(s,a)\big)
$$

$$
\theta \leftarrow \theta + \alpha \,\big(y - Q_\theta(s,a)\big)\,\nabla_\theta Q_\theta(s,a)
$$

The step over the weights θ shifts the weights so that the error decreases — this is a gradient
step, and $\nabla_\theta Q_\theta(s, a)$ is the direction in which the estimate $Q_\theta(s, a)$
grows, so the step goes the opposite way. How exactly this gradient is computed was not covered in
the session: what matters to us is not “how it was computed” but “what it touches” — and it touches
the shared weights, through which all inputs pass at once.

In the session the step was worked through in symbols; for self-checking, here is a worked
example. **The numbers are made up: this is not a run result and not a value from lab 1.** Suppose
the record Q(s, a) held 10 and the TD target came out as y = 30. The error is y − Q(s, a) = 20:
the outcome was better than expected. The step α = 0.1 is the share of the “target − estimate”
difference taken into the estimate in one step: Q(s, a) ← 10 + 0.1 · 20 = 12. The record did not
jump to the target 30 but moved towards it: the gap was 20, now it is 18. The other records — say
Q(s₁, a₁) — are exactly as they were. With a target below the estimate the error would be
negative, and the record would move down, towards the target. For a net the same example is not
computed with numbers: the target and the error are the same, but the step is made by the weights
θ — how much the estimate Q(s, a) changes, and whether the estimates of other states shift,
depends on the weights and on how similar the inputs are.

The phrase of the session, verbatim:

> The same idea of TD learning does not mean the same way of storing and updating value.

The final table of the session is on slide 26, six rows:

| Aspect | Table | Net |
|---|---|---|
| Storage | an explicit record `Q(s, a)` | shared weights θ |
| Reading | lookup by the key | computation over the weights |
| Update | one record changes | the weight vector changes |
| A new state | a new key, no estimate | a new input, a number is there |
| Generalisation | none | carry-over through shared weights |
| Interference | none | can worsen other estimates |

And five conclusions from the next slide:

1. the table stores “state — action” pairs, the net — parameters;
2. reading — a lookup or a computation;
3. an update — local or shared;
4. a new state — a new key or a new input;
5. generalisation does not guarantee correctness.

## Five misconceptions

Before the summary we took apart five statements, each of which sounds plausible:

1. **“A net is simply a very big table.”** No: a net defines a computation through shared
   parameters, not an independent record for every state.
2. **“The experience buffer is the knowledge of the net.”** No: the buffer holds transitions; the
   trained function is represented by the weights. The buffer can be thrown away — the agent stays
   the same; throw away the weights — and there is no agent.
3. **“If the net produces an answer on a new state, it knows that state.”** No: computing an answer
   does not guarantee its correctness.
4. **“Generalisation is always useful.”** No: shared weights carry regularities over, but the same
   update can worsen other estimates.
5. **“A table and a net learn by entirely different ideas.”** No: the TD target can be shared; what
   differs is the representation of the function and the mechanics of the update.

## The actor and the critic: two roles on the same transition

On the same TD transition two new words appeared. We started with the phrase: “we
have just been training a critic, we simply had not called it by that word yet”.

![The actor — the environment — the critic: the critic computes the error “target minus prediction” and learns on it, the actor receives a signal](/img/course/rl/s9-actor-critic.png)

- **The critic** evaluates an action through the already familiar `Q(s, a)`. Its function can be
  stored in a table as well as in a net.
- **The actor** sets the policy `π(a|s)` — the preferences between possible moves.
- After the move the critic computes the TD error: positive — the outcome turned out better than
  expected, negative — worse.
- The critic uses the error for its own update, and the actor receives a signal: whether this move
  should be chosen more often next time.
- In ordinary Q-learning the ε-greedy policy is derived from `Q`, and there is no separately
  trained actor; in the actor–critic method the policy and the value function are two separately
  trained components.

There was no policy gradient formula and no code in the session — their place is in the topics to
come. Here the goal was different: an exact model of the two roles.

## The exit question

The question the session approached its summary with:

> Why does one TD update change one record in the table, while in a net it can affect the estimates
> of many states?

A good answer contains three things: the local record of the table (one chosen record `Q(s, a)`
changes), the shared weights of the net (the vector θ changes) and the participation of those
weights in computations for different inputs (so the estimates of other states can shift too).
Check your answer from memory — if any of the three elements got lost, it is taken apart above, in
the section about one TD transition.

## What to take away

- The main phrase, verbatim: “The same idea of TD learning does not mean the same way of storing
  and updating value”. The knowledge of an agent lives either in records or in weights; there is no
  third place for it.
- And the conclusion of the comparison, straight from the slide: coverage of new states at the
  price of the accuracy of old ones. Not “the net is better”, not “the net is worse” — a trade-off.
- The slides of the deck worth opening again: the comparison of the table and the net — slides 19,
  26 and 27; actor–critic — slide 30.
- The question cards are in the materials (in the session the questions were on slide 16, the
  check — on slides 17–19); above on the page every question has a walkthrough.
- The terms of the session are in the course “Concepts”: [Value table](/en/students/mai/rl/terms/69-tablica-cennostey/),
  [Weights (net parameters)](/en/students/mai/rl/terms/08-vesa/), [Value function approximation](/en/students/mai/rl/terms/67-approksimaciya-funkcii-cennosti/),
  [Interference](/en/students/mai/rl/terms/126-interferenciya/), [Actor–critic](/en/students/mai/rl/terms/68-ispolnitel-kritik/).
- For the exam: the main questions are 7 (RL in tic-tac-toe), 21 (actor–critic) and 22 (function
  approximation with neural nets); support — 8 (tabular methods) and 13 (the fundamental property
  of the state value function — the very “an update changes the estimates of other states”).

## The link to lab 1

Lab 1 has already been handed out (due by 08.12.2026; the current statement, the file kit, the
acceptance criterion and the deadlines are on [the lab 1 page](/en/students/mai/rl/labs/01-krestiki-noliki/)),
and the choice from this seminar is directly about it: the mandatory track of the lab is tabular
TD(0), where knowledge lives in records; a net instead of a table is an optional bonus track, where
knowledge moves into the weights. This seminar adds no new mandatory code.

**The next practice session is not work on lab 1.** Session 10 (08.12 — М80-203СВ-25,
11.12 — М80-202СВ-25) is a webinar, “Car fleet: from problem description to an MDP”, the first
session of the lab 3 block; the format changed on 05.12. Lab 1 gets only a deadline reminder
there — due by 08.12, submit to the chat; no review of the works is scheduled.
