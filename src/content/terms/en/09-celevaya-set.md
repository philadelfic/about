---
title: "Target net"
group: "glubokoe"
order: 110
short: "A frozen copy of the weights that computes the target in the TD update; it is not trained but rewritten every N steps."
confusion: "With the net that is being trained. The trained net is one; the target one is its copy, and its weights are not moved by the gradient, so the target of training does not “run away”."
where:
  - title: "Session 8. The TD formula and three supports"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 9. One TD transition"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

The target net is a copy of the net that does not learn but computes the target for training. In the target formula
`y = r + γ · max Q(s′, ·)` (here `r` — the reward for a step, `γ` — the discount factor, `s′` —
the next state) there stands the estimate of the next position. If it is computed by the same net we are
editing at that moment, the target changes at every step — training chases its own tail. The solution:
keep a second copy of the weights `θ⁻` (`θ` — the weights of the trained net, `θ⁻` — their frozen copy), do not train
it with the gradient and every N steps (N — how many steps we wait between copyings) simply copy the
current weights into it ([Weights (net parameters)](/about/en/students/mai/rl/terms/08-vesa/)).

## The numbers of the session

A copy every 500 environment steps. Together with the experience buffer (100 000 steps) and the `ε` schedule (from 0.3 at
the start to 0.01 at the hundred-thousandth step) this is the third “support” of DQN: each of the three raises the stability
of training, and without the target net the target runs away at every step ([Experience buffer](/about/en/students/mai/rl/terms/10-bufer-opyta/), [The ε schedule](/about/en/students/mai/rl/terms/98-raspisanie-e/),
[DQN](/about/en/students/mai/rl/terms/97-dqn/)).

## Where it is kept

The weights of the target net also lie in the checkpoint: otherwise after loading the target would be computed by a different copy
than before saving ([Checkpoint](/about/en/students/mai/rl/terms/103-chekpoint/)).
