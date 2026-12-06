---
project: 'llm-second-brain'
version: '3.10.0'
lang: 'en'
date: '2026-11-27'
title: 'In-thread repair: a claim instead of a truncation'
summary: 'A model answer that breaks the operation contract is claimed and repaired in the same conversation; every outcome of the cycle has its own counter; the legacy slot mode is cut out: the operation is the only mode and the rollback is a code revert.'
github: 'https://github.com/philadelfic/LLM-second-brain/releases/tag/v3.10.0'
post: 'https://t.me/HobbyOdnogoITishnika'
---

**The main thing: an answer that breaks the operation contract is repaired in the same conversation.**

A model answer that failed the check used to be truncated by a safeguard or silently deferred. Now the operation files a claim, the model answers in the same thread, and the valid answer is written verbatim. And the legacy slot layer that was kept for the rollback is cut out: the operation is the only mode, and the rollback is a code revert.

## 🔧 Repair in the same thread

The eight generative operations got a validator: a contract violation maps to a Russian claim, and the cycle "answer → claim → fix" runs in one conversation, up to `<OP>_MAX_ROUNDS` rounds (default 3). A valid answer is written verbatim. Quarantine is not a loss: the note is frozen for attention as a whole, nothing is saved and nothing is cut. A runaway answer that merely contains "COMPLETE" no longer passes as "nothing is lost": a quarantined split-judge answer is not parsed.

## 🧮 One outcome — one counter

The repair counters became per-operation: the block of an operation in `/health.operations` is the slice of the repair journal by its own slot, and the blocks sum to the global snapshot. There are seven outcomes, each with its own counter: a validator refusal is `off_contract` (including the legitimate coverage-contract refusal of a merge — the pair is deferred, not broken), a transport failure is `transport`, and it never grows the quarantine; a reasoning runaway is `runaway`. A timeout is its own story: exactly one model call, the carrier applied, the job goes to quarantine — instead of the old repeat by backoff. The reasoning runaway on merge and split is classified on its own: an empty `content` with `done_reason = length` and a huge reasoning block lands in its own `budget_eaten_by_reasoning` quarantine counter instead of polluting the contract counters (regression-tested for merge and split).

## ✍️ Quarantine is released by an edit

Editing the note text releases the freeze for all three carriers: summarize, title and classify. The mechanics used to exist only for summarize — frozen headings and classifications waited for an operator.

## 🧯 A merge that does not fit keeps the facts apart

A merge that would not fit the facts no longer smooths the discrepancy: the pair gets a sticky `conflict` link — it survives note edits and is released only by an actual merge. One `dedup_conflict` journal event per pair; the `note_conflict` warning survives edits and goes away with the merge. The environment map degrades to `auto` when nothing but conflict pairs remains.

## 🧹 Storage hygiene

The trash got a TTL — `TRASH_RETENTION_DAYS` (0..3650): the recheck predicate keeps a note edited after the cleanup window opened from being deleted, and the second cleanup pass lives in the expiration job. `/health` carries trash and backup counters; the merge journal is written inside the merge transaction; merge lookups get the `find_merge_entry` hint.

## 🔪 The slot mode is cut out

`SLOT_MODEL` is gone: a start with this flag fails loudly and demands the operation env names. The group names `SUMMARY_*`/`EMBEDDING_*` do not work; `JUDGE_*` is the env of the `judge` operation; `EMBEDDING_DIM`, `EMBEDDING_BATCH_SIZE` and `EMBEDDING_CONCURRENT_REQUESTS` stay — they are vector parameters, not a model. The global `SLOT_*` knobs remain as safeguards. The rollback from 3.10.0 is a revert to the 3.9.0 code: the flag switch no longer exists.

## ⏰ The loop wakes on its own signal

An on-demand background loop that fell asleep over a non-empty queue no longer sleeps off the grown ladder (up to 15 minutes): a fresh note interrupts the wait with its own event — without extra attempts and without resetting the dead-channel ladder. After a long outage the `ok` flags of the operations recover by themselves: a live probe after a 600-second outage recovered in 26.8 s against the 120 s criterion.

## ➕ Also in the release

- the `decision` channel in `/health.operations`: the decision operation reports its model, provider and source like every other operation;
- frozen carriers are visible in `/health.queues`: a job waiting for a human shows up as `attention` instead of vanishing from the counters;
- the acceptance runner reads the contour dynamically — the data root from the container mount, the windows from the slot pause, the version from the image: no more false reds (PASS 174, FAIL 0);
- the dedup judge became multi-label and ships in the `binary` mode: `conflict`/`related` verdicts alongside `duplicate`/`unique`, judged pairs are sticky — not inherited by merge parts, so no false conflicts on parts; `DEDUP_ACTION_MODE=binary` is the default: the prod behavior is unchanged until the owner flips it after the kappa reference and the A/B polygon; the non-binary modes are gated by a daily quota of auto-actions (20/day, floor 0.80);
- the trash TTL (`TRASH_RETENTION_DAYS`): cleanup is disabled in prod (0) until a separate decision;
- rolled out to prod on 2026-12-06: the downtime was about 5 minutes, the smoke test is green, no data loss (1345 notes); dedup stays off in prod, the judge queue (542 pending) is on the owner: enable dedup or cancel the backlog.

## 📦 Upgrade

The database schema, the MCP contract and the REST paths do not change. Upgrading a contour is one window: the new code + the operation env names + removing `SLOT_MODEL`; a contour with the old flag will not start — that is the protection against a half-working state. The rollback is a revert to the 3.9.0 code.

Eight operations speak by contract — and finish the conversation in the same thread 🧠✨
