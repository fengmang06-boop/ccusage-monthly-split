# Monthly project split for ccusage

I wanted to divide one paid Claude Code subscription across project folders without treating API price estimates as money paid. This free Python script runs locally with the standard library. No keys, accounts or telemetry.

```sh
python split.py sample.json 2026-12 100.00
python -m unittest
```

The example prints 66.67 and 33.33. To use real data, run `ccusage claude daily --instances --json > projects.json` in a UTF-8 shell, then pass your file, month and actual payment to split.py. Keep the file and the output private. They contain project names. See [ccusage JSON output](https://ccusage.com/guide/json-output).

Each line gives amount, total tokens and quoted project. The script filters daily dates by calendar month and sums totalTokens. It floors each share to cents and distributes the remaining cents to the largest fractions, breaking ties by project name in UTF-16 order.

The CLI rejects duplicate JSON keys, repeated dates within a project, surrounding whitespace in project keys and contradictory project names. If a totals block exists, its totalTokens must match the full report before filtering. Missing activity can still skew an internally consistent file. A split is an accounting choice. A client's agreement determines what you can charge.

This tool handles one seat with one share per project. If several projects serve the same client, group weights before rounding for client-level reporting.

## Related work

I also publish [SeatSplit Ledger](https://seatsplit-ledger.comet-mink-8698.chatgpt.site/ccusage?utm_source=github). The worked example and browser demo are free. The optional $12 offline edition groups multiple seats by client, reserves overhead and exports private statements. This repository works independently. AI assisted with implementation and tests. Unaffiliated with Anthropic or ccusage.
