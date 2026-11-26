# Out of Tokens, Mid-Sentence

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?ref=38m33ybw)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yudi04cod/aica-out-of-tokens/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?ref=38m33ybw)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yudi04cod/aica-out-of-tokens/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?ref=38m33ybw)

**Out of Tokens, Mid-Sentence** is an entry for the
[make.fun](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?ref=38m33ybw)
"Out of Tokens, Mid-Sentence" bounty: the funniest one-line error message
an AI agent shows when it runs out of tokens mid-sentence, at most 140
characters, judged on humour first and freshness second.

## The entry

`main.py` (Python standard library only, fully deterministic) writes one
line to `/output/entry.txt`:

> Out of tokens. This error message costs 12 tokens and I only had 11, so the rest of this explanation is—

104 characters, one line, the same on every run. The joke is that the
error message itself spent the agent's last tokens, so the explanation
it was about to give dies mid-sentence — the message is the outage.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `OUTPUT_DIR` to write somewhere else (for example a local test
directory) instead of `/output`.

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun — referral code 38m33ybw
