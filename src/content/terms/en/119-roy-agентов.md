---
title: "Swarm of agents"
group: "agenty"
order: 10
short: "\"Several agents on one task: each has its own rule, while the world, the seeds and the score are shared by all.\""
confusion: "\"With a “team”: in a swarm the agents are equal and nobody is the main one, while in a team one is the main one and the rest do what he says.\""
where:
  - title: "Session 5. A fair comparison"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 6. Five characters: the cafe world"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
---

## What it is

A swarm of agents is several agents that solve one and the same task in one and the same world, but by different rules. Each has its own knobs (ε, α, c — see [Strategy knobs](/about/en/students/mai/rl/terms/89-ruchki-strategii/)), the world and the set of seeds are shared by all, and the result is counted by one and the same score. A separate agent answers the question “how do I play”, a swarm — “which of the rules is better and why”.

## How it looks here

The smallest swarm in the course is the tournament of strategies at session 5: five characters live in the cafe world (see [Types of strategies](/about/en/students/mai/rl/terms/88-vidy-strategiy/)), each with its own knobs, while the world, the seed and the number of days are one and the same. At session 6 the movement of the world is added to this swarm: the knobs drift, and on a short horizon the Optimist leads, on a long one — ε with a constant step α. A swarm is measured not by the best run but by the distribution: the median, the IQR and the regret on the same seeds (see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/) and [The rule of corridors](/about/en/students/mai/rl/terms/110-pravilo-koridorov/)).

## Why it is needed

One agent cannot distinguish a bad rule from an unlucky seed: one failure proves nothing (see [A run](/about/en/students/mai/rl/terms/116-progon-izmereniya/)). A swarm answers this question at once: there are many rules, and the world and the seeds are one and the same, therefore it is visible what hits everybody equally (the drift) and what hits a concrete rule. A swarm is also a ready way of checking: add a strategy, run everybody on one set of seeds, compare the corridors.

## Example

> Five knobs in the cafe world: greedy always pulls towards the current best, UCB takes the best with a correction for uncertainty, ε with 1/n honestly averages the whole history, ε with α remembers briefly, the gradient one corrects the preferences. All five play one world, one seed and one and the same number of days — only the rule changes. Over ten days the best is the Optimist: 40.35 of return and 6.70 of regret, while ε with 1/n is second to last, 29.79 and 17.26: ten per cent of the days go to random lunches, and on a short horizon that is the price of exploration which has not paid off yet. Over five million days the order turns over: the regret of ε with α is 1 968 129, of ε with 1/n — 3 683 731, of greedy — 3 691 962. The swarm did not change — the length of the run changed. So the question “which strategy is better” without a horizon has no answer.

## A common mistake

To believe that in a swarm the agents compete for one place. Here each plays one and the same world, counts its own reward and disturbs nobody. A real clash — when the agents play against each other in one episode (see [Self-play: the agent plays against itself](/about/en/students/mai/rl/terms/56-self-play-agent-igraet-sam-s-soboy/)).
