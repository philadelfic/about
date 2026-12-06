---
title: "Kinds of strategies"
group: "strategii"
order: 10
short: "\"Five basic kinds: greedy, ε-greedy, optimistic, UCB, gradient — one problem; they differ in how they spend exploration.\""
confusion: "\"With the “five characters” of the cafe: these are the same five strategies, just with the names of characters.\""
where:
  - title: "Session 3. Five strategies"
    href: "/en/students/mai/rl/seminars/03-mnogorukij-bandit/"
  - title: "Session 6. Five characters"
    href: "/en/students/mai/rl/seminars/06-pyat-hakterov-i-dreyfuyushchaya-kuhnya/"
  - title: "Session 5. The knobs of the strategies"
    href: "/en/students/mai/rl/seminars/05-turnir-strategiy/"
---

## What it is

The course has five basic kinds of strategy, and all five solve one problem: how to divide the steps between exploration (trying what has not been checked yet) and exploitation (taking what has already proved good). They differ not in the design but in the setting — the knobs (see [The knobs of a strategy](/about/en/students/mai/rl/terms/89-ruchki-strategii/)). This list is needed to understand which strategy is meant in a report and in a conversation, and not to look for a sixth one in the course.

| Kind | How it picks | What it pays |
| --- | --- | --- |
| [The greedy policy](/about/en/students/mai/rl/terms/80-zhadnaya-strategiya/) | takes the arm with the best current estimate (the estimate is our number of how much the arm brings on average) | does not try at all: gets stuck on the first lucky arm |
| [The ε-greedy policy](/about/en/students/mai/rl/terms/29-e-zhadnaya-strategiya/) | with probability ε (the share of random probes) — at random, otherwise greedily | a fixed share of probes, even at the cost of a good arm |
| [Optimistic initialisation](/about/en/students/mai/rl/terms/81-optimistichnaya-inicializaciya/) | greedy, but the starting estimate is inflated: Q₀ = 5 (the starting estimate is above the ceiling of the reward) | you have to guess the scale of Q₀ |
| [UCB](/about/en/students/mai/rl/terms/82-ucb/) | the estimate of an arm plus a bonus for the unfamiliar; the constant c sets the size of the bonus | more c — an explorer, less — the greedy policy |
| [The gradient policy](/about/en/students/mai/rl/terms/83-gradientnaya-strategiya/) | a soft maximum over the preferences (see [Softmax (the soft maximum)](/about/en/students/mai/rl/terms/84-softmax-myagkiy-maksimum/)) | a small step and a non-zero probability of a bad arm |

## Five characters: the same strategies, but with names

At session 6 this set was named after characters of the cafe — and that is how it is remembered:

| Character | How it behaves | Strategy | File |
| --- | --- | --- | --- |
| the Regular | found the first cafe — and goes only there | greedy | `greedy.py` |
| Friday | nine days I eat at home, on the tenth I go out: on average every tenth lunch at random (ε = 0.1 — the probability of a probe, not a schedule) | ε-greedy | `epsilon.py` |
| the Curious One | where I have not looked for a long time — that is where I am pulled: the more rarely the arm was taken, the larger the bonus | UCB | `ucb.py` |
| the Drawn One | where the payment was recently above the average — that is where I am drawn | gradient | `gradient.py` |
| the Optimist | everything new is excellent until proven otherwise (the starting estimate Q₀ = 5) | optimistic, Q₀ = 5 | `optimistic.py` |

The characters are not separate algorithms but the same five kinds: change the name — and only the language you tell about them in changes.

Separately about the Drawn One: he does not average anything. Each dish has a preference (“how much I want to try this dish right now”) — it grows when the dish paid above the average and falls when below; the choice goes by a soft maximum over the preferences. So he remembers the latest and does not count the average over the whole history.

## The numbers of the session

Session 3: one run, 1000 sprints, seed 7 (a seed is the number that sets the randomness of a run), a standing world — the true averages of the arms do not change.

| Strategy | Return per sprint | Share of choices for the best arm C |
| --- | --- | --- |
| greedy | 0.31 | 0 % |
| ε-greedy, ε = 0.1 | 1.12 | 76 % |
| optimistic, Q₀ = 5 | 1.26 | 100 % |
| UCB, c = 2 | 1.22 | 93 % |
| gradient | 1.24 | 94 % |
| ceiling (always C) | 1.30 | 100 % |

The return is how much the agent earned on average per sprint; the share of the best is how often it pulled arm C, the best of the three. The greedy policy did not pick the best arm even once: it believed the first lucky one and never let it go.

In the cafe world (session 6, 100 days, seed 7) the Regular against the Curious One: 345.07 against 409.01 by return and 111.44 against 47.50 by regret (how much fell short of the best dish, see [Regret](/about/en/students/mai/rl/terms/107-regret/)).

## Example

> The world: three stalls by the campus, the true averages — A 0.8, B 1.3, C 0.6; the student does not know the averages, the estimate is the average of the rewards seen. Monday: he pulls A, gets 1.1. The estimates: A 1.1, B 0, C 0. What each kind does on Tuesday: greedy — A again (the only one with an estimate above zero), and it will never try B with its 1.3; the optimist (Q₀ = 5) — B, because “everything unchecked is excellent”, on Wednesday C, and only then greedily settles on B; UCB (c = 2) — also B or C: the untried have the maximal bonus; ε-greedy (ε = 0.1) — almost surely A, but roughly every tenth day — at random, and the chance to reach B stays; the gradient one — pulls at random with weights 33/33/33 and after a lucky lunch raises the preference of the lucky one. Five different Tuesdays with one and the same Monday — the whole table of the term in one day.

## A common mistake

Thinking that “five strategies” are five different algorithms. These are five settings of one compromise: a concrete strategy is a kind plus the values of the knobs (see [Configuration of a strategy](/about/en/students/mai/rl/terms/91-konfiguraciya-strategii/)). And the second mistake is looking for a sixth strategy in the list: all five are already in the course, and they differ only in how they spend exploration.
