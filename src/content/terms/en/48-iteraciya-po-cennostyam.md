---
title: "Value iteration"
group: "ocenivanie"
order: 90
short: "“The same Bellman pass but with a maximum over actions: evaluation and improvement in one step.”"
confusion: "“With iterative evaluation: there the policy is given and waits to be computed, here the policy is improved in the same pass.”"
where:
  - title: "Topic 04. The fast form: max instead of the mean"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
  - title: "Topic 04. The loop: evaluate, improve"
    href: "/en/students/mai/rl/topics/04-iterativnoe-ocenivanie/"
---

## What it is

Value iteration — the second way to solve the Bellman equation. The pass is the same, but on the
right side stands the maximum over actions, not the mean over the policy: the evaluation and the
improvement of the rule are done in one step.

$$
v_{k+1}(s) = \max_a \sum_{s', r} p(s', r \mid s, a)\,\bigl[\, r + \gamma v_k(s') \,\bigr]
$$

In words: on the left — the new estimate of cell s, on the right — the best of the actions, and
inside — the same averaging over the outcomes as q in the Bellman equation: because of the slip one
action leads into different cells, and r + γ·v_k(s′) is taken as the mean over them with the
weights p(s′, r | s, a). max_a means “choose the most profitable action”, not average over the
rule.

## How it differs from iterative evaluation

In evaluation (see
[Iterative evaluation](/about/en/students/mai/rl/terms/47-iterativnoe-ocenivanie/)) the policy is
given and waits to be computed: on the right stands the mean over the actions with the weights
π(a|s) — the probabilities of choosing actions. In value iteration the maximum is taken instead —
that is, on every step the rule is improved: in every cell the best action is chosen. So this way
converges to v* — to the optimum, to the values of the best of the possible policies, not to the
estimate of a given policy.

## How much it costs

In the course, on the 3 × 4 maze, both ways were computed: 10 passes at the threshold θ = 0.1
against 233 passes of the full “evaluate — improve” loop, where every policy was driven almost to
zero. In the full loop every policy is carried to the end, rewriting the whole table anew — but
every pass of value iteration immediately improves the rule noticeably. The course’s caveat: 10 and
233 are different stopping criteria, not “twenty times smarter”; the first round of the loop — the
evaluation of “always right” — closed by the same threshold would take 16 passes (see
[The measure of movement and the stopping threshold](/about/en/students/mai/rl/terms/50-mera-dvizheniya-i-porog-ostanovki/)).

## Example

> One cell — two destinies. In the evaluation of “always right” cell S8 has no choice: the policy
> only knows “right”, the step runs into a wall, and the limit of the estimate is v(S8) = −2.42.
> Value iteration in the same cell enumerates all four moves: down from S8 leads straight to the
> exit, q = 7.33 — the maximum takes “down”, and v*(S8) = 7.33. One application of the operator —
> and the evaluation, and a ready improved rule. What it costs in passes: value iteration at
> θ = 0.1 stops on the 10th pass already with v(S6) = 3.40, whereas the “evaluate — improve” loop
> needs 233 passes for the same optimum (three evaluations almost to zero).

## Common mistake

Mixing value iteration up with improvement over Q: improvement changes the policy, while value
iteration changes both the estimate and the policy in one pass. And the second mistake — expecting
from it a table “like humans have”: it is a slow method, it suits small tasks with a known model of
the environment.
