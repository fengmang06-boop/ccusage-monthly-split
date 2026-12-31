# Monthly project split for ccusage

I wanted to divide one paid Claude Code subscription across project folders without treating API price estimates as money paid. This free Python script runs locally with the standard library. No keys, accounts or telemetry.

```sh
python split.py sample.json 2026-12 100.00
python -m unittest
```

The example prints 66.67 and 33.33. To use real data, run `ccusage claude daily --instances --json > projects.json` in a UTF-8 shell, then pass your file, month and actual payment to split.py. Keep the file and the output private. They contain project names. See [ccusage JSON output](https://ccusage.com/guide/json-output).

## Does your billing cycle start mid-month?

Use the first and last **included** dates on the bill. If the next cycle starts December 15, finish this one on December 14. The script uses calendar dates as written in the report, without timezone conversion.

~~~sh
python split.py sample.json "2026-11-30 to 2026-12-14" 100.00
~~~

Arc has 5,000 + 115 tokens and Birch has 100. The 85 tokens on December 15 belong to the next cycle. Dividing $100 by the 5,215 included tokens gives Arc $98.08 and Birch $1.92 after rounding. You can [check both examples in the browser](https://seatsplit-ledger.comet-mink-8698.chatgpt.site/split?utm_source=github) without uploading your logs.

Each line gives amount, total tokens and quoted project. The script filters daily dates by calendar month or inclusive date range and sums totalTokens. It floors each share to cents and distributes the remaining cents to the largest fractions, breaking ties by project name in UTF-16 order.

The CLI rejects duplicate JSON keys, repeated dates within a project, surrounding whitespace in project keys and contradictory project names. If a totals block exists, its totalTokens must match the full report before filtering. Missing activity can still skew an internally consistent file. A split is an accounting choice. A client's agreement determines what you can charge.

This tool handles one seat with one share per project. If several projects serve the same client, group weights before rounding for client-level reporting.

## Try a six-day split without a token report

[Open the free calculator](https://seatsplit-ledger.comet-mink-8698.chatgpt.site/?utm_source=github#quick) and choose **By day**. Set **Bill paid** to **12.04** and **In house** to **2.00**. Use these fictional dates, including both endpoints. Leave December 2 and 3 vacant.

| Row | First day | Last day | Expected at $12.04 |
| --- | --- | --- | ---: |
| Bill | 2026-11-29 | 2026-12-04 | $12.04 |
| A | 2026-11-29 | 2026-11-30 | $3.35 |
| B | 2026-12-01 | 2026-12-01 | $1.67 |
| C | 2026-12-04 | 2026-12-04 | $1.67 |

**Where do the last two cents go?** Subtract the 200-cent reserve. Each day is worth 1,004 ÷ 6 cents. Group days before rounding. A and vacancy each get 334⅔ cents. B and C each get 167⅓ cents. Round down, then give one cent each to A and vacancy. The house keeps $3.35 plus $2.00, making **$5.35**.

Change the bill to **$12.03**. A and vacancy tie for the one remaining cent. A gets it, so only the house changes, to **$5.34**. Choose **Cost note for** to preview a client. Try starting B on November 30 to see an overlap, then restore December 1.

The Python script uses tokens. To repeat this example in the optional offline ledger, enter one seat, a $2.00 reserve and weights of 2, 1, 1 and 2 for Client A, Client B, Client C and an internal vacancy row. The ledger cannot import the free note or check day counts. Renaming clients can change tied cents. Check each amount and period before sharing. Keep the audit CSV private.

## Related work

I also publish [SeatSplit Ledger](https://seatsplit-ledger.comet-mink-8698.chatgpt.site/ccusage?utm_source=github). The worked example and browser demo are free. The optional $12 offline edition groups multiple seats by client, reserves overhead and exports private statements. This repository works independently. AI assisted with implementation and tests. Unaffiliated with Anthropic or ccusage.
