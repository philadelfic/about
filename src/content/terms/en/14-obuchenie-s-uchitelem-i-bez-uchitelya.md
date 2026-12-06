---
title: "Supervised and unsupervised learning"
group: "osnovy"
order: 40
short: "\"Two neighbours of RL: with a teacher there are ready answers, without a teacher — only structure in the data.\""
confusion: "\"With a “predictive model”: to predict the demand does not mean to make the decision that is later paid for.\""
where:
  - title: "Topic 01. The three paradigms of learning"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
  - title: "Topic 01. When RL is really needed"
    href: "/en/students/mai/rl/topics/01-oblast-primenimosti/"
---

## What it is

Besides reinforcement learning (RL) the course also goes through two more kinds of machine learning — they are constantly confused with reinforcement.

- **Supervised learning**: there are labelled examples with correct answers, the model learns to reproduce them.
- **Unsupervised learning**: there are no correct answers, the machine looks for structure in the data — groups of similar things, anomalies, a compressed description of the data.
- **RL**: instead of an answer — an environment, actions and a reward; one has to learn to pick actions so that the total reward over all time grows.

Each kind is taken apart separately in the group “Types of learning in ML”: [Supervised learning](/about/en/students/mai/rl/terms/121-obuchenie-s-uchitelem/), [Unsupervised learning](/about/en/students/mai/rl/terms/122-obuchenie-bez-uchitelya/), [Semi-supervised learning](/about/en/students/mai/rl/terms/123-poluobuchenie-s-uchitelem/), [Self-supervised learning](/about/en/students/mai/rl/terms/124-samoobuchenie/) and [the general map](/about/en/students/mai/rl/terms/125-obuchenie-s-podkrepleniem-v-obshchej-kartine/).

## How it looks in examples

The price of an apartment from its features — supervised: every listing has an answer. Finding similar clients of a bank — unsupervised: there is no labelling, one has to find groups. A system that keeps the temperature in a data centre — RL: nobody says what to do, but comfort is paid for. In saper 4 × 4 it is the same: there are no correct answers, there are only +1 for a win and −1 for a mine at the end of the game.

## The border runs through the question

The teacher answers the question “what is correct”, unsupervised — “how the data is built”, RL — “what to do to get the reward”. A demand forecast is not yet a decision: to predict how many orders there will be and to choose where to drive are different tasks, see [A prediction is not a decision](/about/en/students/mai/rl/terms/13-prognoz-ne-reshenie/).

## Example

> The same set of 1 000 clients of a bank — three different tasks. To predict the sum of purchases for a year: past years have ready answers — supervised learning. To split the clients into similar groups: there are no correct answers, we look for structure — unsupervised learning. To give twenty clients a personal discount: the answer — did the client bring profit — will appear only after your decision, and past discounts cannot be cancelled — this is RL. In saper it is the same: a table “this cell is the correct move” does not exist, the mine placements are new every time; there are only +1, −1 and the consequences.

## A frequent mistake

To take RL where the task is solved without it. If there is an exact method (the transportation problem) or experimenting with the environment is impossible (a churn forecast from history), learning from the consequences cannot be started.
