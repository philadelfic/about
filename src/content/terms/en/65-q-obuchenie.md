---
title: "Q-learning"
group: "ocenivanie"
order: 270
short: "“We learn the value of an action but aim at the maximum: exploration does not enter the target.”"
confusion: "“With SARSA: the same TD formula, but max instead of the value of the next action.”"
where:
  - title: "Topic 05. A split policy: Q-learning"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 7. The Q table and the TD update"
    href: "/en/students/mai/rl/seminars/07-saper-4x4/"
  - title: "Session 11. One transition — two targets"
    href: "/en/students/mai/rl/seminars/11-pochemu-sarsa-i-q-obuchenie-vybirayut-raznoe/"
---

## What it is

Q-learning — a TD method (training over temporal differences, see
[The TD update](/about/en/students/mai/rl/terms/58-td-obnovlenie/)) with a split policy: the
target — the reward for the step plus the best estimate of the next state, and what the agent
actually chose does not participate in the target.

$$
\delta = r + \gamma \max_b Q(s', b) - Q(s, a), \qquad Q(s,a) \leftarrow Q(s,a) + \alpha\delta
$$

Term by term: δ — the TD error (see
[TD error](/about/en/students/mai/rl/terms/05-td-oshibka/)), that is how far the target diverged
from the current estimate; r — the reward for the step; γ — the discount factor;
max_b Q(s′, b) — the best of the action estimates in the next state s′; Q(s, a) — the estimate of
the pair “state, action”; α — the share of the error taken per step (see
[α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)).

## Why this way

The target does not depend on what we actually chose: the maximum over all actions is taken, that
is “the best possible continuation”. So exploration (ε-steps, where ε — the share of steps given
to chance, see [ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)) does
not enter the target and does not disturb the training.

## How it looks in our course

Minesweeper: one cell is updated — that pair “state, cell” whose step has just happened. The
comparison with [SARSA](/about/en/students/mai/rl/terms/64-sarsa/) — one line: in SARSA the target
has Q(s′, a′), in Q-learning max Q(s′, ·).

> Minesweeper 4 × 4, α = 0.1, γ = 0.9. The agent opened cell s (the reward for the step is 0) and
> ended up in s′, where the estimates of the neighbours are 0; 0; 0; 0.5. The target = 0 + 0.9 ·
> max Q(s′, ·) = 0 + 0.9 · 0.5 = 0.45. The estimate of the pair (s, a) was 0.2: δ = 0.45 − 0.2 =
> 0.25, the new estimate is 0.2 + 0.1 · 0.25 = 0.225. Even if the agent’s own move was an
> ε-random one, it does not enter the target — the maximum over the next state is taken, not what
> the agent did.

The numbers of the session: on the 3 × 4 maze (α = 0.1, ε = 0.1, a thousand episodes, seed 7)
Q-learning reaches an error of 0.94 — on the first episode the error is still 2.52, and the
threshold of 2.00 is passed on episode 132. In Minesweeper 4 × 4 over a hundred thousand games —
96.8 % of wins.

## Common mistake

Mixing Q-learning up with a greedy policy: it is a rule of training, and you can act however you
like — usually ε-greedily, otherwise nothing gets tested. And the second, mandatory one: a
terminal transition has no maximum over actions in the target — there is nothing beyond the exit,
and the target of such a step is computed separately: in our maze it is −1 + 0.9 · 10 = 8.00, and
in the variant where the reward for the outcome comes at the very end of the game (Minesweeper and
chess with a neural net), the target of such a step is simply the reward r (see
[Terminal state](/about/en/students/mai/rl/terms/22-terminalnoe-sostoyanie/)). Otherwise we evaluate a position that no longer exists.
