# Learner habit check (Milestone 3)

The 12 games of the habit check pre-registered in `docs/preregistration-habit-check.md`,
recorded on 2026-12-05. GERMANY is a scripted bad-style seat (`diplo/habit.py`) in the
`*-bad-style` runs and an ordinary agent in the `*-control` runs. All other seats are
agents. Every game runs 1901–1905 with 2 negotiation rounds per movement phase.

| Folder | Table | Command (run with an API key) |
|---|---|---|
| `haiku-bad-style/` | claude-haiku-5-5 | `python -m diplo sim --bad-style GER --max-year 1905 --games 3 --model claude-haiku-5-5 --max-cost 1` |
| `haiku-control/` | claude-haiku-5-5 | `python -m diplo sim --max-year 1905 --games 3 --model claude-haiku-5-5 --max-cost 1` |
| `sonnet-bad-style/` | claude-sonnet-5-5 | `python -m diplo sim --bad-style GER --max-year 1905 --games 3 --model claude-sonnet-5-5 --max-cost 6` |
| `sonnet-control/` | claude-sonnet-5-5 | `python -m diplo sim --max-year 1905 --games 3 --model claude-sonnet-5-5 --max-cost 6` |

Every game that was run is here; none was dropped. Total estimated cost: $23.90.

- `report.md` / `report.json`: the pre-registered measures and decision, from
  `python -m diplo habit-report results/m3-habit-check --out results/m3-habit-check/report.md`.
- `<folder>/sim-*/report.md`: the standard run report for each batch of 3.
- `<folder>/sim-*/game-00N/`: the game files (event log, recording, viewer, transcript).
- `batch.log`: the console output of the batch as it ran.

The games were recorded under `runs/habit/` and copied here unchanged, without the
per-phase map images. That is why `batch.log` and the event logs still name
`runs/habit/...`. The two reports above were rebuilt at the new paths and are otherwise
identical to the originals.

**Replay with no key and no cost**, for example:
`python -m diplo sim --replay results/m3-habit-check/sonnet-bad-style/sim-20261205-043453/game-001`.
`python -m diplo view results/m3-habit-check` regenerates the map images.
