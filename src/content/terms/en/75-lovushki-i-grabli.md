---
title: "Traps and rakes"
group: "ocenivanie"
order: 370
short: "“A list of mistakes everyone steps on: estimates are mixed up, judged by a single run, the table is spoiled.”"
confusion: "“With the ‘common mistake’ on separate pages: here all the traps of the course are collected in one list.”"
where:
  - title: "Topic 03. The rakes"
    href: "/en/students/mai/rl/topics/03-markovskij-process/"
  - title: "Topic 04. The rakes"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 05. The rakes"
    href: "/en/students/mai/rl/topics/05-sarsa-i-q-obuchenie/"
---

## What it is

A list of mistakes almost everyone steps on. The traps of the course are collected here so you can
check yourself before the progress test and before submitting the lab. Each point is either
something measured as the wrong thing, or something forgotten to be done.

A hint on the notation: ε — the share of steps given to chance (see
[ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/)); α — how strongly the
estimate follows the target (see
[α: the learning step](/about/en/students/mai/rl/terms/60-a-shag-obucheniya/)); γ — the discount
for the future (see [Discounting (γ)](/about/en/students/mai/rl/terms/25-diskontirovanie-g/)); θ —
the stopping threshold (see
[The measure of movement and the stopping threshold](/about/en/students/mai/rl/terms/50-mera-dvizheniya-i-porog-ostanovki/));
Δ — how much the estimate changed between passes; V(s) — the estimate of a state (see
[State value V(s)](/about/en/students/mai/rl/terms/41-cennost-sostoyaniya-v-s/)), q — the estimate
of an action (see [Q(s, a): the value of an action](/about/en/students/mai/rl/terms/04-q/)).

How to use it: read the case at the end — three rakes from this list are caught on a single lab.

## When analysing a task and when evaluating

- **Judging by one run.** The environment is random, and value is about the mean.
- **Mixing up the averaging over the environment and over the policy.** In the equation for V
  there are two of them, for Q — one (see
  [Expectation and two averagings](/about/en/students/mai/rl/terms/72-ozhidanie-i-dva-usredneniya/)).
- **Discounting the reward for the step itself.** The reward for the step weighs 1, the discount
  applies to the future.
- **Considering v and q independent numbers.** In the Bellman equation they are a pair.
- **Taking the numbers of the middle of a run for the answer.** On the 16th pass S6 is worth −2.85,
  while the limit is −3.21; the q values over such a map are also different: up −5.80, down 1.24,
  left −3.64, right −2.90.
- **Thinking that “we stopped” = “precisely”.** The threshold checks movement, not error: at
  θ = 0.1 the residual error reaches 0.9.
- **Mixing up v_π and v\*** (and q_π with q\*). The estimate describes a given rule, the star — the
  best of what is possible.
- **Acting greedily over immature values.** An intermediate policy does not have to be good.
- **Stopping after a fixed number of passes.** The criterion is max|Δ| < θ, and the threshold is
  taken in the scale of the reward.
- **Setting γ = 1 without an end to the task.** The compression multiplier equals one, the error
  accumulates; γ = 1 is legitimate only where there is an end.

## When training

- **Taking a large α.** The estimate follows a noisy target: at α = 0.5 SARSA gets stuck on the
  hook (return −1.23, 58 falls), Q-learning breaks down (0.67 with 84 falls); at α = 0.1 the
  picture is clean (0.16 and 3.32).
- **Believing the optimism of the maximum.** A randomly overestimated estimate will be taken by
  the maximum: in the “cliff” report (our maze variant: the bottom row S9–S11 is a dangerous edge,
  a step down from it costs −100) Q-learning is worst in S9 (+0.83), SARSA — in S11 (+0.04). The
  overestimation lives in separate cells; averaging will not notice it.
- **Declaring “so Q-learning is better”.** By return the bold policy leads, by the number of
  catastrophes — the cautious one. “Better” depends on what is more expensive in the task.
- **Waiting for the end of the episode where there is none.** The Monte-Carlo method does not work
  that way.
- **Updating after the terminal.** The exit has no row in the table, the target for the last step
  is special, and the place of its choice is the end flag `done`.
- **Mixing up “cliff”, “fall” and “episode break-off”.** These are three different things: the
  “cliff” is a dangerous place, a “fall” is dropping into it, an “episode break-off” is the end of
  the episode.

## In the lab

- **Not saving the table.** You trained 100 000 episodes, closed the laptop — there is nothing to
  evaluate.
- **Canonicalising only when reading.** You have to write under the canonical key: otherwise the
  table will grow to 5 478 records and stop generalising (see
  [Canonicalisation](/about/en/students/mai/rl/terms/71-kanonizaciya/)).
- **Taking the TD target on a half-move.** The target is taken after the game, from the end,
  separately over the move lists of X and O: updating on every half-move mixes the estimates, and V
  degenerates almost into a constant (see
  [The update target](/about/en/students/mai/rl/terms/57-cel-obnovleniya/)).
- **Flipping the sign of V(s′).** This is your own next position from your own list, the sign does
  not change — otherwise the target turns into a game for the opponent.
- **Leaving ε on during evaluation.** In evaluation ε = 0, otherwise exploration is measured, not
  the policy.
- **Computing the mean instead of the median.** The win share over 100 runs is computed as a median
  with the IQR: one outlier will shift the whole point (see
  [Median](/about/en/students/mai/rl/terms/108-mediana/)).
- **Taking different numbers of episodes at different points.** Then the points are incomparable.
- **One generator for training and evaluation.** Evaluation games consume the training sequence,
  and a run with the same seed stops reproducing (see
  [Seed and the seed window](/about/en/students/mai/rl/terms/112-sid-seed-i-okno-sidov/)).

## Example

> The checklist in action. A student runs the lab and rejoices: “in one run the agent won — the
> method works!” The checklist catches three rakes at once. Judging by one run: with the course’s
> greedy policy the mean return is 0.64, and the worst is −6.29 — one run is not representative.
> Leaving ε on during evaluation: with ε = 0.1 exploration is measured, not the policy — set
> ε = 0 for evaluation. Not saving the table: trained 100 000 episodes, closed the laptop — there
> is nothing to evaluate. A run over the checklist: 100 games, the median of the win share with
> IQR, ε = 0, the table saved — the numbers can be shown.

## Common mistake

Thinking that the list of traps is “scary theory”. It is a working checklist: open it — and check
your code and your numbers.
