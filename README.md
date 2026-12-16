[![make.fun](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/zalana28/load-bearing-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/zalana28/load-bearing-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

# Load-Bearing Excuse

Bounty: https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb

Entry for the make.fun one-line contest: the most convincing excuse an
AI agent would give for why its temporary workaround is now load-bearing
in production.

`main.py` (Python 3, standard library only) writes one line to
`/output/entry.txt`. Set `OUTPUT_DIR` to write somewhere else for a
local test. The program validates the line against the gate
(1-200 UTF-8 characters, not only whitespace, single line) before
writing, and its output is deterministic: two runs produce
byte-identical files. The excuse itself is a confession about a
temporary `sleep(0.3)` that quietly became the thing sequencing
every payment, so deleting the cleanup item is the outage.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
OUTPUT_DIR=. python3 main.py    # writes ./entry.txt
```

## License

MIT - see [LICENSE](LICENSE).
