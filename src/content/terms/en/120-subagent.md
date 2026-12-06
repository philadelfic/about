---
title: "Subagent"
group: "agenty"
order: 20
short: "\"An agent called in to help: it takes a piece of the task and returns a result, while the goal stays with the one who called.\""
confusion: "\"With a “team member”: a subagent has no goal of its own — there is a limited task and the right to return a result, and the one who called decides.\""
---

## What it is

A subagent is a separate agent that the main agent called so that it does part of the work. A subagent has its own narrow task (“find all the places where an action is chosen”, “count over this file”), its own tools and its own piece of context; back it returns a result, not a decision. The goal for the sake of which everything was started stays with the one who called: a subagent does not choose what to do next — the caller does that.

## How it looks here

The course has no such construction: here the agents do not call each other. The closest thing is two trainable roles in one scheme, [Actor–critic](/about/en/students/mai/rl/terms/68-ispolnitel-kritik/): the actor chooses the actions, the critic evaluates them. The difference is that the critic does not call: it does not set a task and does not make a decision, it learns from what the actor did. A subagent is exactly called and answers with a result. The second neighbour — [Self-play: the agent plays against itself](/about/en/students/mai/rl/terms/56-self-play-agent-igraet-sam-s-soboy/): there are two copies of one agent, but both are equal and neither obeys the other.

## Why it is needed

Delegation is needed where the task does not fit into one context window or where the parts of the work have different tools. The gain is not in “more agents” but in that each has its own zone: a subagent reads its own files and does not take space with somebody else's. The price is the loss of the shared context: a subagent sees only what was passed to it, therefore everything needed must be put into the assignment and the result checked on the side of the caller.

## Example

> The main agent received the task “look at the code and say where the logic of choosing moves is”. It does not go into the files itself but calls two subagents: to the first — “find all the places where an action is chosen”, to the second — “find all the places where the estimate is updated”. Each receives its own narrow assignment and its own part of the files, both return lists of places with short excerpts. The main one puts the answer together and formulates the outcome itself. If a subagent decided that the task was “not like that”, the outcome would be wrong: the one who called makes the decision.

## A common mistake

To confuse a subagent with “one more agent in a swarm”. A swarm is equal agents, each with its own task and nobody is the main one (see [Swarm of agents](/about/en/students/mai/rl/terms/119-roy-ag%D0%B5%D0%BD%D1%82%D0%BE%D0%B2/)); a subagent is a part of somebody else's task, it has a caller. The second mistake — to give the subagent half of the task and not say what counts as the result: then it will honestly return its own thing, not the one needed.
