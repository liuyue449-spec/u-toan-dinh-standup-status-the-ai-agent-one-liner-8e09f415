# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/liuyue449-spec/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/liuyue449-spec/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

An entry for the [make.fun](https://make.fun/competitions/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415) bounty **Standup Status: The AI Agent One-Liner**.

## What it does

`main.py` writes one funny status update an AI agent would give at the daily
standup — 160 characters or less — to `/output/entry.txt`:

> Shipped 12 PRs and deleted 400 lines nobody missed. Working on the test that only fails when I am watched. Blocked: a human approving their own typo.

149 characters. Shipped / working on / blocked, in the agent's own voice, with
specific numbers and a punchline that lands on the human in the loop.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else instead of `/output`
(useful for local runs and checks). The line is deterministic: the same
text every run, so the graded text is exactly the text reviewed here.

## License

MIT — see [LICENSE](LICENSE).
