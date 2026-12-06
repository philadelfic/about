---
title: "Checkpoint"
group: "glubokoe"
order: 130
short: "\"A file with the trained net: the weights, the target copy, the state of the optimiser and the seed.\""
confusion: "\"With the experience buffer: the buffer is not put into a checkpoint — it is a consumable of training.\""
where:
  - title: "Session 8. Saving what is trained: the table goes into a file"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
  - title: "Session 8. Weights are the memory"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

A checkpoint is a file with the trained net. Ours is `checkpoint_NNNNN.pt`, where NNNNN is the number of games at which training was stopped. Inside the file: the weights of the net and of its target copy (see [Weights (the parameters of a net)](/about/en/students/mai/rl/terms/08-vesa/), [The target net](/about/en/students/mai/rl/terms/09-celevaya-set/)), the state of the Adam optimiser (see [Optimiser (Adam)](/about/en/students/mai/rl/terms/102-optimizator-adam/)), the step counters and the seed (see [The seed and the seed window](/about/en/students/mai/rl/terms/112-sid-seed-i-okno-sidov/)).

## Why it is needed

So that training can be stopped and continued from the same place, and the trained net can play without training again. The memory of a net is the weights, and they lie in the file as ordinary data: to save what has been learnt means to save the file.

## How it looks here

The checkpoint at 10 000 games weighs 886 217 bytes — less than a megabyte, and it checks out by hand: four arrays of 54 600 float32 numbers (the weights of the net, the weights of the target copy and the two memories of Adam) make 873 600 bytes, the remainder of about 12 600 — the counters and the bookkeeping. This is the very net that scored 6.4 % of wins against a random player in class. There is no experience buffer in the checkpoint: it is a consumable of training, and for playing it is not needed. The value table (see [The value table](/about/en/students/mai/rl/terms/69-tablica-cennostey/)) is saved separately and differently — through `pickle`: it is a dictionary with estimates, not weights. The principle is one — what has been learnt lies in a file; only the data itself differs.

## Example

> Where the 886 217 bytes come from. The net has 54 600 weights, each stored as float32 — 4 bytes: one array of weights is 54 600 × 4 = 218 400 bytes. There are four such arrays in the checkpoint: the weights of the trainable net, the weights of the target copy and the two memories of Adam (m and v) — 4 × 218 400 = 873 600 bytes. Up to 886 217 there remain about 12 600 bytes — the step counters, the seed and the service wrapping of the file. Two practical conclusions follow. First: delete a checkpoint — lose all the training, because the weights are the memory. Second: if only the weights are saved and the state of Adam is forgotten, further training goes “with an empty memory” — the weights are the same, but m and v are zeroed, and the first steps after the loading will not be the ones from before the saving: training continues from the wrong point.

## A common mistake

To put everything in a row into the checkpoint: the experience buffer is not put there. And the second one: confuse a checkpoint with saving a table — the table is `pickle`, the net is `torch.save`; the files differ in structure, and one cannot be loaded instead of the other.
