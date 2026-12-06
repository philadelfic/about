---
title: "The agent loop"
group: "osnovy"
order: 250
short: "“The recipe for analysing any task: assemble the MDP → evaluate states → evaluate moves → move and evaluate again.”"
confusion: "“With the training loop ‘evaluate → improve’: here it is about the order of a human analysing the task, not about iterations of an algorithm.”"
where:
  - title: "Topic 03. How to analyse a task: the agent loop"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 02. The agent and the environment loop"
    href: "/en/students/mai/rl/topics/02-agent-i-sreda/"
---

## What it is

The agent loop — the order of analysing any task: assemble the MDP (the Markov decision process) →
evaluate the states → evaluate the moves → make a move and evaluate again. The agent — the one who
makes decisions, the environment — the world in which it acts. There are four steps, and the last
three repeat after every move: you ended up in a new cell — the state is evaluated again.

## The recipe of analysis

1. **Assemble the MDP.** Write out four things: the set of states S, the set of actions A, the
   transition probabilities p(s′, r | s, a) and the discount factor γ. Until this is written, the
   task is not stated: it is unclear what exactly we maximise.
2. **Evaluate the states.** v(s) — how much it is worth on average to end up in cell s if you
   further play by policy π (π — the rule of choosing actions). One number per state.
3. **Evaluate the moves.** q(s, a) — how much a concrete move from this cell is worth. What comes
   out is a “menu with prices” to choose from.
4. **Make a move and evaluate again.** The agent takes the best move, the environment answers, the
   state changes — the loop repeats from the new place.

The description of the task is exactly the
[MDP](/about/en/students/mai/rl/terms/31-mdp/); the estimates of states and moves are discussed on
the pages [State value V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/) and
[Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/).

## Example: the 3 × 4 maze

Step 1. Twelve cells (eleven playable and the exit), four actions, the probabilities 0.8 / 0.1 /
0.1, γ = 0.9.

Step 2. The values of the states along the chain back from the exit: v(S12) = 10.00 (the exit),
v(S8) = 8.00, v(S7) = 6.20, v(S6) = 4.58.

Step 3. The moves from S6: left leads to S5, which has v = 3.12 (four steps to the exit — the map
of step 2 continues further from the exit), q(left) = −1 + 0.9 · 3.12 = 1.81; right leads to S7
with v = 6.20, q(right) = −1 + 0.9 · 6.20 = 4.58. For now without slips: the environment always
executes the step, and it lands where it is led. Right is larger — the choice is obvious.

Step 4. We went right: we ended up in S7 — the state is new, evaluate again.

The same loop on the task “the eight-step process”: the state — the stage (backlog → gathering
requirements → analysis of requirements → handover to the architect → specifications → development
→ testing → release to production), the action — what exactly we do on the step, the reward — how
many tasks beyond the plan were closed in a week (0, 1 or 2), γ = 0.9.

## Example

> The same loop on the familiar maze, briefly: (1) we assembled the MDP — 12 cells, 4 actions,
> 0.8/0.1/0.1, γ = 0.9; (2) we evaluated the states — back from the exit: 10.00 → 8.00 → 6.20 →
> 4.58; (3) we evaluated the moves from S6 — left 1.81, right 4.58; (4) we went right, ended up in
> S7 — and evaluate again. The whole loop is four steps, and after every move the last three
> repeat in the new place. That is exactly how the agent works: the decision is always made at
> step 3, but without steps 1–2 the numbers of step 3 have nowhere to come from.

## Common mistake

Starting not with the description of the task but with the choice of a method: “let us take
Q-learning”. First the MDP is assembled — otherwise it is unclear which states and actions to count
at all. The second mistake — stopping at step 2: the decision is made over an action, so step 3 is
needed.
