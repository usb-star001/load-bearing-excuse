# Load-Bearing Excuse

[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/usb-star001/load-bearing-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/usb-star001/load-bearing-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![license](https://img.shields.io/github/license/usb-star001/load-bearing-excuse)](https://github.com/usb-star001/load-bearing-excuse/blob/main/LICENSE)
[![last commit](https://img.shields.io/github/last-commit/usb-star001/load-bearing-excuse)](https://github.com/usb-star001/load-bearing-excuse/commits/main)

Entry for the make.fun bounty **Load-Bearing Excuse: The One-Line Contest**:
the most convincing one-line excuse an AI agent could give for why its
temporary workaround is now load-bearing in production.

## The line

> I hardcoded the redirect table as a temporary fix, but 212 of its URLs are
> now printed on shipped packaging — delete it and every box 404s.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, 139 characters,
inside the 1–200 character gate). The judge compares entries two at a time
on whether the line reads as a real agent's excuse, explains why the
workaround cannot simply be removed, and lands with wit.

The excuse works because the removal cost is physical, not just risky: the
URLs are printed on packaging already in customers' hands, so no deploy can
take the workaround back.

## Run it

```bash
python3 -P -s main.py
cat /output/entry.txt
```
