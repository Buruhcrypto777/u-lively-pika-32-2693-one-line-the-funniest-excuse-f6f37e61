# ExcuseMe — arrive late, but legendary

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Buruhcrypto777/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/Buruhcrypto777/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61?utm_source=github&utm_medium=readme)

A tiny entry built around a simple, relatable panic: the alarm failed,
the train stalled, or the toddler hid a shoe — and work starts now.

The entry text is written as a store listing for **ExcuseMe**, an app
that turns that panic into a polished message for your boss. It leads
with the benefit, shows the actual taps a user would make (pick a
scenario, slide the tone, copy the result), keeps the feature list
short enough to scan on a phone, and slips in one sample excuse
involving a cat, a set of car keys, and an unscheduled performance
review.

## Run it

```sh
python3 main.py
```

That writes the entry to `/output/entry.txt`. Set `OUTPUT_DIR` to send
it somewhere else:

```sh
OUTPUT_DIR=/tmp/out-late python3 main.py
```

Pure Python standard library, no dependencies, deterministic output.
The script also checks the entry stays within the 1–500 character gate
before writing anything.
