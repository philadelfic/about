---
title: "Unsupervised learning"
group: "tipy"
order: 20
short: "\"There are no correct answers: the model looks for structure in the data itself — groups, similarities, anomalies.\""
confusion: "\"With reinforcement learning: there the answer is absent too, but the signal comes from the consequences of actions, not from the structure of the data.\""
where:
  - title: "Topic 01. The three paradigms of learning"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

Unsupervised learning is when correct answers do not exist at all, and the model looks for structure in the data: which points are similar (clustering), which examples are atypical (anomalies), how to compress the data without losing the meaning in it (dimensionality reduction). The difference from the teacher is in which question the model answers: the teacher answers the question “what is correct”, unsupervised learning — “how is the data built”.

## How it looks here

There are no direct unsupervised tasks in the course, and this must be said directly, not inventing an example. The closest thing that occurs is the analysis of results: the median and the IQR over the runs ([Median](/about/en/students/mai/rl/terms/108-mediana/), [IQR (corridor)](/about/en/students/mai/rl/terms/109-iqr-koridor/)) — that is a description of data, not learning. And one more place where it is easy to confuse: [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/) — when the agent with ε = 0.1 tries the new, it collects data about what it did not know before; but it does not look for structure, it checks a concrete action in a concrete situation. That is exactly why exploration is not unsupervised learning.

## Example

> 1 000 games of saper 4 × 4. Throw the result out of them — the moves themselves will remain. Nobody will say which game was a lucky one, but by the sequence of moves two types of play are visible: aggressive (many moves in a row in one direction) and careful (walking around the edge). That is exactly what clustering does: to sort by similarity when the classes are not given in advance. Compare with another task on the same data: when the same 100 000 games train a strategy, a mark appears (a win or a mine) — and the task stops being “unsupervised”, because the mark already exists.

## A common mistake

To believe that “unsupervised” means “without a signal”. No: the signal exists — it is the structure of the data, only it is not a numeric label but a similarity. The second mistake — “an agent without a target answer is unsupervised learning”: RL has a signal, the reward, and it comes from the environment, not from the structure of the data. The general map of the types — [Reinforcement learning in the general picture](/about/en/students/mai/rl/terms/125-obuchenie-s-podkrepleniem-v-obshchej-kartine/).
