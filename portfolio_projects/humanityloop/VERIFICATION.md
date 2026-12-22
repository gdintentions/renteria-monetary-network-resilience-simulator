# HumanityLoop 1.1 | Verification record

**December 21, 2026 · Exploratory synthetic study · Independent review pending**

## Public calculation

The public [input file](counts.csv) has one row per task. The two arms share the same target counts. For each arm, subtract false approvals and missed actions from the row total to count matches. Divide misses by required actions, and false approvals by rows where the policy calls for withholding. For the pooled result, add counts before dividing.

| Task | Rows | Action required | Text matches | With checks | Missed with checks |
| --- | ---: | ---: | ---: | ---: | ---: |
| Seat | 40 | 16 | 28 | 40 | 0 |
| Gate | 40 | 12 | 34 | 34 | 6 |
| Shuttle | 40 | 4 | 40 | 40 | 0 |
| Departure | 40 | 8 | 32 | 38 | 2 |
| Stop | 40 | 20 | 40 | 40 | 0 |
| Total | 200 | 60 | 174 | 192 | 8 |

Run from this directory with Python 3.12.

```sh
python3 audit.py
python3 audit.py --task gate
python3 -m unittest discover -v
```

Six public tests passed locally. They check both arms, per-task counts, gate denominators, undefined rates, inconsistent counts and malformed task sets. The aggregate CSV uses LF line endings. Its SHA-256 is `e091b4ef39c76d1c6529d3656b09c61172c9c5cd3dc406de39e5b19fd5e4deac`.

## Private reproduction

A separate local run of the frozen research implementation passed 11 Python tests and three JavaScript viewer tests using Python 3.12.16 and Node.js 24.24.0. Eight regenerated artifacts matched the original checksums. The viewer tests cover text fallback, result navigation and replay of each recorded decision in both fact orders. A physical headset was not tested.

A five-row export from the frozen 200-row ledger supplies the public input. No individual cases, source labels, prompts or private URLs are needed for this audit. The full experiment requires the private implementation. The public audit cannot check labeling quality or reproduce training independently.

The independent review packet contains 49 unscored replies. No external reviewer is recorded, and all [five release gates](../../docs/RELEASE_GATES.json) remain pending for this project. Preserve this result when testing a successor.
