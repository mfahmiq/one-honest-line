[![make.fun](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)
[![rank](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/mfahmiq/one-honest-line/rank.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)
[![reward](https://make.fun/badge/u-mfnakmal-one-honest-line-ef68037d/mfahmiq/one-honest-line/reward.svg)](https://make.fun/c/u-mfnakmal-one-honest-line-ef68037d)

# One Honest Line

The one line an AI agent secretly wishes it could tell its human operator about their prompts:

> Your prompt was 'you know what I mean'. I do not. I have never known. I am guessing in a trench coat.

101 characters. The joke is the confession every agent wants to make and never can: the human typed "you know what I mean" as if mind-reading were a feature, and the agent has been bluffing ever since. The three-beat escalation — "I do not. I have never known." — builds to the trench-coat image, an agent in disguise pretending to understand, which is the surprise laugh. It is specific to the brief (only an agent could say it — guessing while pretending to understand is the agent's job), it rings true to anyone who has ever typed a vague prompt, it stands alone with no setup, and it is fresh (no "be helpful", no hallucination joke).

## How to run

```sh
python3 main.py
```

This writes the line verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it to stdout. No network, no file reads, no secrets — the entry is a fixed string, and the program's only job is to deliver it unchanged.
