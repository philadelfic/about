---
title: "Softmax (the soft maximum)"
group: "bandity"
order: 90
short: "It turns preferences into probabilities through exponents: π_i = e^{H_i} / Σ e^{H_j}."
confusion: "With uniform choice and with the hard maximum: softmax always leaves a non-zero probability to a bad arm."
where:
  - title: "Session 6. The Drawn One: how he chooses and how he learns"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Lab 2. What to fill in"
    href: "/en/students/mai/rl/labs/02-laboratornaya-2/"
  - title: "Session 4. What we checked about the gradient one"
    href: "/en/students/mai/rl/seminars/04-mir-poshel-nestacionarnost/"
---

## What it is

Softmax (the soft maximum) is turning preferences into probabilities:

$$
\pi_i = \frac{e^{H_i}}{\sum_j e^{H_j}}
$$

Read term by term: we take the preference of each arm H_i, raise it to an exponent (e is a mathematical constant, about 2.72) and divide by the sum of such numbers over all arms. What comes out is the probability π_i of picking arm i, and the sum of the probabilities is always one. The larger the preference, the higher the probability, but no probability is ever zero.

## Why the soft maximum is needed

The hard maximum always picks one arm and leaves not the slightest chance to learn about the others. Softmax picks an arm by probabilities: the closer the preferences are to one another, the more impersonal the choice. That is what makes it exploratory (see [Exploration and exploitation](/about/en/students/mai/rl/terms/30-issledovanie-i-ispolzovanie/)).

## The numbers of the session

H = (0, 0, 0) gives ⅓ to each arm; H = (1, 0, 0) gives 0.58 · 0.21 · 0.21: the exponents are e¹ ≈ 2.72 and two ones, the denominator is 2.72 + 1 + 1 ≈ 4.72, so the first dish gets 2.72/4.72 ≈ 58 %, not 50 %. An update with reward r = 1.3, average 1.0 and step η = 0.1: +0.02 to the picked arm and −0.01 to the others; the unpicked are penalised — otherwise the preferences would never change.

## Example

> H = (0, 0, 0): all the exponents equal 1, probabilities of ⅓ each. H = (5, 0, 0): even with such a skew the bad arms keep a non-zero chance, e⁰/(e⁵ + 2) ≈ 0.7 % — softmax never locks an arm shut, and that is its exploratory strength. And the exponent widens the gap: an advantage in preferences of 5 times turns into an advantage in probabilities of almost 150 times.

## A common mistake

Thinking that softmax “almost always picks the best”. With close preferences it picks almost at random — and that very property is what makes it exploratory. And second: confusing softmax with temperature: η is the pace of updating the preferences, not a parameter of softmax; the larger it is, the more every observation skews the choice (at η = 0.1 the shares 33 / 33 / 33 turn into 34 / 33 / 33, and at η = 1 — into 40 / 30 / 30).
