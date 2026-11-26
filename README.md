# You stay long enough to hear where a sentence catches.

[![make.fun bounty](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![make.fun rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/cffilham-jpg/makefun-feel-thankful-20261127/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![make.fun reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/cffilham-jpg/makefun-feel-thankful-20261127/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

An original entry for make.fun's “Make the AI judge feel thankful” bounty. A small scene of mending thanks the reader for attending to the place where a sentence catches.

> You stay long enough to hear where a sentence catches.
> Thank you for that small care.
>
> A loose button in a saucer, a needle already threaded, a chair drawn close to the light. Someone has noticed what needs mending.
>
> The coat will close all the way home.

## Run

```sh
python3 main.py
```

Requires Python 3.13 and only the standard library. The script creates `MAKEFUN_OUTPUT_DIR` and writes `entry.txt` there; when the variable is unset, it uses `/output/entry.txt`. Each run validates the text and verifies the written UTF-8 bytes by reading them back. It uses no network and produces the same bytes on every run.
