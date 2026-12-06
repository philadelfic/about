---
title: "The world (a realisation of the drift)"
group: "strategii"
order: 60
short: "\"One concrete path of the drift, hard-wired into the script: all configurations and teams have the same one.\""
confusion: "\"With the “environment” of the course in general: here a concrete realisation of the drift in the simulator, not an abstract environment from an MDP.\""
where:
  - title: "Session 5. A fair comparison"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
  - title: "Session 5. What the tournament showed"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The world in the simulator is one concrete path of the drift: how the true averages of the arms (dishes) change from step to step. It is computed from the world seed, so for everyone who is compared the world is the same: it depends neither on the strategy nor on the agent seed. The drift of the averages is non-stationarity itself (see [Non-stationarity](/about/en/students/mai/rl/terms/86-nestacionarnost/), [The drift of the averages](/about/en/students/mai/rl/terms/87-dreyf-srednih/)).

## What it is needed for

A fair comparison (see [A fair comparison](/about/en/students/mai/rl/terms/92-chestnoe-sravnenie/)) requires that all strategies play in one world: otherwise the difference in the return is explained by somebody having got a more generous world. Hence the question of session 5 “why does everybody have the same numbers”: because the world is one and the script is deterministic.

## How it differs from the environment

The “environment” in an MDP (see [MDP](/about/en/students/mai/rl/terms/31-mdp/)) is the rules of the problem: transitions, rewards, the end of an episode (see [The environment](/about/en/students/mai/rl/terms/02-sreda/)). The “world” in the simulator is a concrete realisation of those rules for one launch: one trajectory of the drift of the averages over the arms.

## The numbers of the session

The world of the tournament: five levers (options of choice) with starting averages 0.3 / 0.7 / 1.1 / 1.5 / 1.9, σ = 0.05, bounds 0.1–1.9. It was on such a world that the configurations were compared. The cafe world of session 6 is built differently: four groups of three dishes, corridors of the averages 0.8–1.3 / 0.95–1.8 / 0.6–0.8 / 0.1–1.2 — the width of the corridor is the spread of the dish.

## Example

> Before any run the script builds the path of the drift from the world seed (777 + world number): five levers start with averages 0.3 / 0.7 / 1.1 / 1.5 / 1.9 and from then on wander every step by the rule μ ← μ + 0.05·noise within the bounds 0.1–1.9. This path — the “world” — is one for all: all ten configurations and all four teams of the tournament receive the same increments, so everybody's numbers matched (config 6 for everybody: share of the best 67 % [66–68], return 1.53 [1.52–1.54]). A change of the world seed is already another world: the same config 5 gives 75 % [74–78] on world 1 and 66 % [61–69] on world 2. A comparison inside a world is fair, because the world is shared; a comparison between worlds is two different realisations of the drift, and no conclusion can be drawn from it.

## A common mistake

Confusing the world and the environment: the world is one launch, the environment is the rules by which it is obtained. And the second mistake is to think that “everybody has the same numbers” means “the simulator models nothing”: the shared world is exactly what makes the comparison fair.
