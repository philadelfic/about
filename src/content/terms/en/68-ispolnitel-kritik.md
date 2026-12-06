---
title: "Actor–critic: who chooses the actions and who evaluates them"
group: "ocenivanie"
order: 300
short: "“Two trainable roles: the actor chooses actions, the critic evaluates them and adjusts the policy through the TD error.”"
confusion: "“With the ‘actor’ and the ‘critic’ on a human team: here both roles are trainable functions, and the critic decides nothing itself — it only evaluates.”"
where:
  - title: "Topic 05. Actor–critic: two roles"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
  - title: "Session 8. One line instead of a table"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. The actor and the critic: two roles on the same transition"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

Actor–critic — a family of reinforcement learning methods in which choosing actions and evaluating
them are done by two separately trained components.

## The two roles

**The actor** sets the policy π — the rule of choosing actions: the probabilities or preferences
of actions in state s. The notation π(a|s) reads as “the probability of choosing action a in
state s” (see [Policy](/about/en/students/mai/rl/terms/27-strategiya-politika/)). The actor answers
the question: “Which action to choose?”

**The critic** evaluates the quality of a state or an action. In real methods the critic may use
V(s) — the value of a state (see
[State value V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)) — or Q(s, a), the
value of an action (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/));
for this walkthrough we take Q. The critic answers the question: “How good is this choice?”

The critic does not choose actions, and the actor does not replace the evaluation of their
consequences.

## How one step of training goes

1. The actor chooses action a in state s.
2. The environment returns the
   [Reward](/about/en/students/mai/rl/terms/23-voznagrazhdenie/) r and the next state s′.
3. The critic compares its estimate with the update target (see
   [The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)) and computes the
   [TD error](/about/en/students/mai/rl/terms/05-td-oshibka/) δ — how far the outcome diverged
   from the expectation. The specific formula of the target depends on the variant of the method.
4. A positive error means the outcome turned out better than the critic expected; a negative one —
   worse.
5. The critic uses δ to refine its value function. The same signal participates in the update of
   the actor’s policy.

> The 3 × 4 maze, the critic stores V. In S6 the critic expects 4.5. The actor in nine cases out
> of ten chooses the greedy “right”; the environment with a slip of 0.8/0.1/0.1 threw the agent
> down, into S10 (V(S10) = 3.12). Target: −1 + 0.9 · 3.12 = 1.81. δ = 1.81 − 4.5 = −2.69 — the
> outcome is worse than expected. The critic lowers V(S6), and the actor makes “right” slightly
> less likely: the move that led to disappointment happens less often. The same δ trains both
> roles: the critic — to evaluate more precisely, the actor — to choose better.

On Minesweeper 4 × 4 this is visible literally: a cell had an estimate of 0, you opened it and the
game ended in a win (the reward +1) — the difference “got minus expected” is +1, and the actor
reinforces this move; you stepped on a mine — the difference is −1, and the move, on the contrary,
is moved away from.

The TD error ties the training of both components together: the critic learns to evaluate more
precisely, and the actor — to choose better.

## A table or a neural net

The actor and the critic are not obliged to be neural nets. Each component can be represented:

- **by a table** — with explicit records for individual states and actions (see
  [Value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/));
- **by a neural net** — with shared weights over which the estimates or the action probabilities
  are computed.

The distinction “a table or a net” concerns the way the functions are represented. The distinction
“an actor or a critic” concerns their role. These are two independent distinctions, and the border
runs not where it seems: more detail — in the section
[When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).

## How this differs from Q-learning

In ordinary [Q-learning](/about/en/students/mai/rl/terms/65-q-obuchenie/) the ε-greedy policy is
derived directly from the Q estimates: usually the action with the maximum estimate is chosen, and
with some probability — a random one. There is no separately trained actor.

In the actor–critic method the policy exists separately from the value function. The actor chooses
actions, and the critic evaluates them and helps update the policy through the TD error.

This material explains only the roles and the general mechanism. The policy gradient, advantage
and neural net architectures are not covered here.

## Self-check questions

<div class="qa">
<details>
<summary>1. How does the role of the actor differ from the role of the critic?</summary>
<p>The actor sets the policy of choosing actions, while the critic evaluates states or actions.</p>
</details>
<details>
<summary>2. Why does the same TD error participate in the training of both components?</summary>
<p>The critic uses the error to update its estimates, while the actor receives through it a signal
about how well the chosen action met the expectations.</p>
</details>
<details>
<summary>3. Why does having a function Q in Q-learning not yet make it an actor–critic method?</summary>
<p>In Q-learning the policy is derived from Q, while in the actor–critic method there is a separate
trainable policy.</p>
</details>
</div>
