---
title: "The mask of legal moves"
group: "osnovy"
order: 110
short: "\"A mark “this move is not allowed”: the net gives an estimate to all the moves, the environment keeps only the legal ones.\""
confusion: "\"With a “bad move”: the mask cuts off the moves that do not exist in the position — it is a technical cut by the list of legal actions, not an estimate of which move is good.\""
where:
  - title: "Session 8. Actions: 4 672 = 64 × 73 and the mask"
    href: "/en/students/mai/rl/seminars/08-nejroset-vmesto-tablicy/"
---

## What it is

The mask of legal moves is a mark “this move is not allowed now”. The net or the table gives an estimate to all the actions at once, and the mask cuts off the inadmissible ones, so that the maximum is taken over the moves that can really be made.

## What it is for

In chess, out of 4 672 possible moves only twenty are legal in the starting position: for most of the others there is simply no suitable piece on the chosen cell or the path is blocked, some lead to an occupied cell, and in other positions a move can also leave the king under check. If the maximum is taken over all of them, the agent will plan impossible continuations and learn on positions that do not exist.

## How it looks here

There are 4 672 = 64 × 73 actions in total: 64 cells “from” and 73 ways to move from each (56 sliding moves, 8 knight moves and 9 promotions). In the target formula (the target is the number towards which training pulls the estimate of a move) the maximum is taken only over the legal moves, and the estimates of the illegal ones are lowered or masked to minus infinity.

## Example

> Tic-tac-toe, to see the mask without chess. The net gives nine estimates, one per cell: [0.2, 0.5, −0.1, 0.4, 0.3, 0.1, 0.3, 0.6, 1.9]. Cell 9 is occupied by the opponent — there is no move there, but it is exactly the one that scored the maximum 1.9. The mask puts −∞ on it, and argmax falls on cell 8 with the estimate 0.6. Without the mask the agent would “choose” the occupied cell, the environment would reject the move — and training would go along a continuation that does not exist. In chess it is the same, only wider: the estimate is given to all 4 672 slots, and in the starting position the maximum is taken over the twenty legal ones.

## A frequent mistake

To forget the mask in the target formula: the target is computed along a continuation that does not exist, and training drifts aside. The second — to confuse legality with a prohibition by the rules: a legal move is the one available in the position, not the one that is “pretty”.
