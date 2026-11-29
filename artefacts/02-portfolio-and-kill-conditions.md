# 02 · The Portfolio and Kill Conditions

*Day 1. Fills charter sections 1 and 2.*

Lesson: [Why Pilots Fail, the Portfolio and Kill Conditions](https://study.modernaipro.com/learn/lessons/l6a-pilots)

You start from the three efforts on sheet 01. You diagnose each one, add any new initiative you want to fund, put them in order, and write what would stop each of them. You write the stop before the start.

## Step 1 · Diagnose each effort on five lenses

The first explanation on offer is nearly always the technology. Check the other four before you accept it.

| Lens | The question |
|---|---|
| **Model, or ownership?** | Who owned the outcome? Was there anyone to own it in production? |
| **Workflow** | Was the work redesigned, or was AI added on top of it? |
| **Data** | Did the pilot run on a hand-cleaned sample while production runs on the real feed? |
| **Incentives** | Who gains and who pays? Do they sit in the same team? |
| **Volume** | Does enough work go through it to move a P&L line, and do people keep using it? |

| Effort | The lens that actually stalled it | The lens everyone blamed | Your evidence (from sheet 01) |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

## Step 2 · Name the failure it is most exposed to once people use it

Some efforts get used and then break. The lesson lists seven kinds of failure after adoption.

| Kind of failure | What would have caught it |
|---|---|
| **Cost**: it works and the bill does not | Cost per outcome against a baseline, and a cap per person |
| **Proxy metric**: the input is rewarded | An outcome measure chosen before the start |
| **Savings booked early** | No role is cut until volume and quality are read on a date set in advance |
| **Public quality**: fine on average, fails at the edge | The error rate on the worst cases, and a human fallback |
| **Security**: more access than the task needed | Least access for the agent, and backups it cannot reach |
| **Compliance and risk**: who is allowed to use it | Access decided by role before the rollout, with a named owner |
| **Vendor and geopolitics** | An exit plan, a second supplier, terms and region checked |

| Initiative | The failure it is most exposed to | The signal that would show it early |
|---|---|---|
| | | |
| | | |
| | | |

## Step 3 · Vanity or sanity

Label every initiative, and say so openly. Vanity is allowed. Not knowing which one you are funding is not.

| Initiative | Vanity or sanity | Why you say so | If vanity: the budget ceiling, and the operational use case it must hand over to |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

## Step 4 · Readiness, then order

**The four gates.** Score the organisation on each gate from 0 to 100, with one line of evidence. The weights and the 70% line are the lesson's. The lesson does not give a scoring guide for a single gate, so agree the scores with your pair.

| Gate | Weight | Your score (0 to 100) | Evidence |
|---|---|---|---|
| Cultural foundation | 35% | | |
| Technical infrastructure | 25% | | |
| Process maturity | 25% | | |
| Change capability | 15% | | |
| **Overall** (weight × score, added up) | | | Below 70%: close the gaps before you begin |

**The candidates.** Score each initiative from 0 to 10 on five factors. Above 7.0 reads as sanity. Below 4.0 reads as vanity.

| Initiative | Problem specificity and economic clarity (0.30) | Technology readiness (0.25) | Workflow integration (0.20) | Competitive landscape and vendor maturity (0.15) | Risk and governance readiness (0.10) | Score |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |
| | | | | | | |

You can do this by hand, in a spreadsheet, or with `python tools/score.py` (see [`docs/SCORING.md`](../docs/SCORING.md)).

**The order.** The first slot goes to the highest readiness, not the biggest headline.

| Position | Initiative | Why it sits here | Stage (basic LLM, retrieval on your own data, or agent) | Cost per task (measured, from your Level 4 work) |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| Waits | | What it waits for | | |

**What you left out, and why.** One line per omission. This is the clearest evidence that you made choices.

| Not doing | Why |
|---|---|
| | |
| | |

## Step 5 · Kill conditions

A kill condition is evidence, named before an initiative starts, that would stop it. It has four parts: a signal you can observe, a threshold, the date the signal is read, and the person with authority to stop the spending. Add the consequence you agree in advance, so that reading the signal is a decision and not a debate.

Every initiative needs **both sides**:

- **If nobody uses it.** For example: usage on day 100 is below usage on day 10.
- **If people do use it**, and cost per outcome, access or risk crosses a line.

Write dates as days counted from the start ("day 100"), so the page still reads true if the start moves.

| Initiative | Side | Signal (an outcome, not a proxy) | Threshold | Read on | Who calls it (the budget holder) | Consequence: continue, fix or kill |
|---|---|---|---|---|---|---|
| | Not used | | | | | |
| | Used, and it crosses a line | | | | | |
| | Not used | | | | | |
| | Used, and it crosses a line | | | | | |
| | Not used | | | | | |
| | Used, and it crosses a line | | | | | |

If an initiative depends on a vendor pilot, the lesson's abort signs can be kill conditions too: the vendor misses its first milestone; integration needs unexpected custom development; pricing changes during the pilot; performance drops at production data volumes; support response runs more than 50% over the SLA.

## What a good entry looks like

| A wish | A kill condition |
|---|---|
| "We'll stop it if it isn't working." No signal, no threshold, no date, nobody to make the call. It will never trigger. | "Stop if usage on day 100 is below usage on day 10." The budget holder reads it on a stated day. If it is below the line, the spending stops and the lessons pass to the next initiative. |

- **The signal is an outcome.** Resolution, cost per case, usage on day 100. Never "lines of code generated" or "queries processed".
- **The threshold was set in advance.** The lesson's early-warning examples: usage below 60% for a week, quality below 75% of baseline, team participation below 40%.
- **The owner holds the budget.** Not the team that built the system.
- **Scope is held.** One function first, with 3 to 5 KPIs. The lesson gives a pilot that grows to the whole enterprise and 20 or more KPIs a 78% failure rate within 60 days.

## What the reviewer will press on

- Which lens really stalled each effort, and what is your evidence that it was not the model?
- Why is this initiative first? What waits because of it?
- You called this one sanity. Who are the daily users asking for it?
- Read me one kill condition. Who reads the signal, on which day, and what happens the next morning?
- Where is the stop on the *cost* side? Heavy use can pass the 100-day test and still break the budget.
- What did you leave out?

If you cannot write a kill condition for an initiative, you do not yet know what it is for.

**Practise it first.** [Mission 1 · The P&L autopsy](https://study.modernaipro.com/learn/sim/tessaly-pnl-autopsy) asks for the same triage on a company you have never seen.

Filled by ____________ · checked by my pair ____________ · date ________
