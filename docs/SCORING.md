# The Three Scores, by Hand and by Script

The lessons give three weighted scores and one set of cost multiples. Each is a short sum. This page shows each one by hand, then the command that does it for you.

The script only multiplies. The scores you put in are your judgement, and a sponsor will ask for the evidence behind each one.

The figures in the worked sums below are from the fictional example in `example/`. They are example values.

## 1 · Readiness: four gates

Score the organisation on each gate from 0 to 100. Multiply by the weight. Add up.

| Gate | Weight | Example score | Weight × score |
|---|---|---|---|
| Cultural foundation | 35% | 75 | 26.25 |
| Technical infrastructure | 25% | 80 | 20.00 |
| Process maturity | 25% | 65 | 16.25 |
| Change capability | 15% | 70 | 10.50 |
| **Overall** | | | **73.0** |

**The line:** below 70%, close the gaps before you begin.

The lesson gives the weights and the line. It does not say how to score a single gate. Write one line of evidence beside each score and agree it with your pair.

```bash
python tools/score.py readiness worksheets/readiness.csv
```

The worksheet has four rows. Keep the first column as it is: `culture`, `technical`, `process`, `change`.

## 2 · Initiatives: five factors

Score each initiative from 0 to 10 on five factors. Multiply by the weight. Add up.

| Factor | Weight | Example: job write-up assistant | Weight × score |
|---|---|---|---|
| Problem specificity and economic clarity | 0.30 | 8 | 2.40 |
| Technology readiness | 0.25 | 9 | 2.25 |
| Workflow integration | 0.20 | 8 | 1.60 |
| Competitive landscape and vendor maturity | 0.15 | 7 | 1.05 |
| Risk and governance readiness | 0.10 | 9 | 0.90 |
| **Score** | | | **8.2** |

**The lines:** above 7.0 reads as sanity. Below 4.0 reads as vanity. The lesson does not name the band in between.

```bash
python tools/score.py initiatives worksheets/initiatives.csv
```

One row per initiative. The script prints them highest score first. That is a starting order, not the final one: the lesson says to sequence by readiness, and you may have a reason, such as a data gate, to hold a high scorer back. Write the reason down.

## 3 · Vendors: eight dimensions

Score each vendor from 0 to 10 on eight dimensions. Multiply by the weight. Add up.

| Dimension | Weight | Example: write-up vendor A | Weight × score |
|---|---|---|---|
| Feedback architecture | 20% | 9 | 1.80 |
| True cost economics | 15% | 7 | 1.05 |
| Self-improvement | 15% | 8 | 1.20 |
| Multi-vendor compatibility | 15% | 9 | 1.35 |
| Compliance and security | 15% | 8 | 1.20 |
| Industry expertise | 10% | 8 | 0.80 |
| Validation (the 30-day trial) | 5% | 8 | 0.40 |
| Future-proofing | 5% | 8 | 0.40 |
| **Score** | | | **8.2** |

**The lines:** 8.0 and above marks a strong candidate. Below 6.0, consider alternatives.

```bash
python tools/score.py vendors worksheets/vendors.csv
```

## 4 · Cost scaling

A pilot's bill is not the production bill. The lesson gives multiples of what a 10-user pilot cost.

| Stage | Multiple | Example: a 9,000 pilot |
|---|---|---|
| 10-user pilot (months 1 to 2) | 1× | 9,000 |
| 100-user deployment (months 3 to 5) | 8 to 12× | 72,000 to 108,000 |
| 1,000-user enterprise (months 6 to 14) | 50 to 80× | 450,000 to 720,000 |

```bash
python tools/score.py scale 9000
```

## How the script rounds

Scores are shown to one decimal place, and a half rounds up: 8.35 shows as 8.4. The line is then applied to the number shown.

## Checking the script

```bash
python tools/score.py --selftest
```

It needs no key and no network. Among other things, it checks that the example worksheets still give the numbers the example charter quotes.
