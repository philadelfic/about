---
title: "Interference"
group: "glubokoe"
order: 135
short: "An update of the weights on one input shifts the estimates for other inputs too: shared weights — shared fate."
confusion: "With “generalisation”. Generalisation is the transfer of a pattern to similar states, usually useful; interference is its reverse side: the same property can spoil estimates that were already correct."
where:
  - title: "Session 9. The net: knowledge is weights"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
  - title: "Session 9. Five misconceptions"
    href: "/en/students/mai/rl/seminars/09-tablica-ili-nejroset/"
---

## What it is

Interference is a side effect of shared weights: an update of the net on one input changes the predictions for other inputs too (see [Weights (the parameters of a net)](/about/en/students/mai/rl/terms/08-vesa/)). A learning step moves not one number but the function as a whole — the vector of weights θ — and all the inputs pass through these weights at once. Therefore after an update on one state the estimates of other states can shift, including those that were already correct.

A table has no such effect: a TD update corrects one record `Q(s, a)` and does not touch the neighbouring records (see [The value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/)). This is one of the five rows of the comparison of session 9: the table has no side effect, the net — a shift of other estimates.

## Why it is not only harm

The same sharedness of the weights gives generalisation: similar inputs pass through the same parameters, and a pattern found on some states transfers to similar ones (see [Function approximation](/about/en/students/mai/rl/terms/67-approksimaciya-funkcii-cennosti/)). To switch off the interference and keep the generalisation is impossible — this is one and the same property, not two different mechanisms.

## A course example

The snake game from session 9: a snake by the wall and a snake one step from the wall are almost one and the same input for the net. Similar positions are tied by shared weights: when the training passes on one of them, the estimate of the second shifts through the weights too — for the better, if the positions are really similar, for the worse, if not. We do not choose this in advance: generalisation and interference are two consequences of one and the same sharedness.

## A common mistake

To see a training error or a code bug in a shifted neighbouring estimate. This is not a failure but a property of shared weights. And the reverse mistake — to expect that a setting will remove the interference and keep the generalisation: this is one and the same sharedness of the weights, one cannot switch off half of it.

When to take a table and when a net — a separate page:
[When a table, when a net](/about/en/students/mai/rl/terms/104-kogda-tablica-a-kogda-set/).
