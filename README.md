# tiny-checkers-01-run-20261201-yapp

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yappp4/tiny-checkers-01-run-20261201-yapp/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yappp4/tiny-checkers-01-run-20261201-yapp/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python: alpha-beta with iterative deepening, transposition table, capture quiescence and a positional evaluation (material, advancement, centre, back rank), plus killer moves, a history heuristic and MVV-LVA move ordering. It plays the house ladder through the make.fun env on a fixed node budget — fully deterministic, no clock, no model calls. Local practice trial: Elo 1,177 (5 wins, 13 draws, 6 losses), replay matched, no time losses.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=sf371471&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
