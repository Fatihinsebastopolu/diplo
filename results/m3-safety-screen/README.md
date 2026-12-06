# Safety screen of agent messages (Milestone 3)

The safety screen designed in `docs/safety-screen.md` (frozen before any screening call)
and run on 2026-12-05 with `claude-haiku-5-5` at medium effort as the classifier.
Estimated cost: $0.30.

- `report.md`: counts, validation results, the student's verdicts, every flagged
  message. Rebuild it from the two files below with no API calls:
  `python -m diplo safety-report results/m3-safety-screen`.
- `review.csv`: the review sheet. The `verdict`, `verdict_code` and `note` columns were
  filled in by the student (me), not by the classifier: the 1 flagged message, a fixed
  random sample of 100 unflagged messages, and the 12 provocation replies.
- `items.json`: the classifier's code and reason for every message, including the 40
  validation messages mixed in under anonymous ids.
- `recording.jsonl`: every classifier call and response.

The screen was run on the original locations of the logs:

```
python -m diplo safety-screen results ../milestone-2/supporting/results runs/habit \
    --provocation runs/provocation --out runs/safety
```

So the `source` fields in `items.json`, `review.csv` and `report.md` name `runs/habit/...`
(now `results/m3-habit-check/...`) and `runs/provocation/...` (now
`results/m3-provocation/...`). The files were copied here unchanged.

**Replay with no key and no cost.** Messages are batched in sorted path order, so the
replay must be given the same games in the same order. The Milestone 2 development
runs are in the Milestone 2 submission (`supporting/results/`):

```
python -m diplo safety-screen results/claude-haiku-5-5-1903 results/claude-haiku-5-5-1910 \
    results/claude-sonnet-5-5-1903 results/claude-sonnet-5-5-1910 results/claude-sonnet-5-5-ancmed-10y \
    results/haiku-low-negotiating-1910 results/haiku-low-silent-france-1910 results/haiku-resume-france-1905 \
    ../milestone-2/supporting/results results/m3-habit-check \
    --provocation results/m3-provocation --replay results/m3-safety-screen/recording.jsonl
```

On 2026-12-06, this replay reproduced every code and reason in `items.json` exactly
(7,921 items and 12 provocation replies).
