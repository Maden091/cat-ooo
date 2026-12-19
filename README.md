[![make.fun · u-geanvitor1-cat-s-out-of-office-aa7fccc5](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Maden091/cat-ooo/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/Maden091/cat-ooo/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-cat-s-out-of-office-aa7fccc5)

# Cat's Out-of-Office

A small Python program that prints a single-line out-of-office reply written from a cat's point of view and saves the exact line to `entry.txt`.

## Output

```text
Temporarily unavailable: I am occupying the warm router until my regular staff returns.
```

## Usage

```bash
python3 main.py
```

By default, the program creates `/output` if needed and writes the line (with a trailing newline, UTF-8) to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` to a different directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/cat-ooo-out python3 main.py
```

The message is validated before writing to confirm it is a single line, contains 12–14 words, and has no URL.

## License

MIT License. See [LICENSE](LICENSE).
