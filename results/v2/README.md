# v2 results, checkpoint

Partial snapshot committed 2026-12-08 while the run chain is paused (laptop battery).
Dataset: branch data-v2.1 at harness commit 82e39ee, the thirteen sources under data/v2/.
Settings: 5 samples per cell, four prompt types, no distributions recorded, one model loaded at a time.

| model | v2-numeric | v2-categorical |
|---|---|---|
| qwen3.5-9b | complete, 19,160 cells | complete, 9,580 cells |
| gpt-oss-20b | partial, 12,032 of 19,160 cells | not started |
| qwen3.8-27b | not started | not started |

Files are gzip-compressed per model and track; rows are unchanged. Resume the remaining runs with
`scripts/run_v2_chain.sh` (finished cells are cached by prompt hash and skipped). Metrics are not
computed on this checkpoint; they follow once all six runs are complete.

Note: the chain stalled overnight on 2026-11-25/26 because the machine slept on battery; the
timestamps in run_chain.log reflect that, not model speed.
