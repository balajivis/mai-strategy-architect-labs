# 04 · Build, Buy or Wait, and the Vendor Stance

*Day 2. Fills charter section 3.*

Lesson: [Build vs Buy and Vendor Strategy](https://study.modernaipro.com/learn/lessons/l6a-vendors)

Whether one product should build or buy a component is Level 5 work. Here the question is the organisation's stance across every initiative at once: what it builds, what it buys, what it waits for, and how it keeps the power to leave.

## 1 · One answer per initiative

| The stance | When it applies |
|---|---|
| **Buy** what is proven or commodity | Vendors already compete on results. The lesson's rule is "buy first, build only when necessary". |
| **Build** where your advantage is | The parts that stay yours whichever vendor you use: the integrations, the evaluation sets, the data. |
| **Wait** where the capability is not proven | Waiting is a decision with a date attached. It is not an indefinite delay. |

| Initiative | Build, buy or wait | The reason | If "wait": the date or the signal that reopens it |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

Read top to bottom, that column is your vendor stance. It is one answer per initiative, not one answer for the organisation.

## 2 · The evaluation you require before any AI contract is signed

| | |
|---|---|
| **Who runs it** | |
| **On whose data** (yours, not the vendor's demo) | |
| **For how long** | |
| **What score stops the purchase** | |
| **Is production pricing agreed before the pilot starts?** | |

**The lesson's 30-day validation:** risk mapping in days 1 to 5; a proof of concept on real data in days 6 to 15; performance testing on at least 700 test cases in days 16 to 25; a go or no-go decision in days 26 to 30.

**Score each vendor** from 0 to 10 on eight dimensions. 8.0 and above marks a strong candidate. Below 6.0, consider alternatives.

| Dimension | Weight | What it asks | Vendor: | Vendor: |
|---|---|---|---|---|
| Feedback architecture | 20% | How quickly and automatically can outputs be checked? | | |
| True cost economics | 15% | Is pricing transparent, and does it hold when the pilot becomes production? | | |
| Self-improvement | 15% | Does it take in new data, detect drift and roll back when performance drops? | | |
| Multi-vendor compatibility | 15% | Standard APIs, data you can export, the right to test competitors in parallel | | |
| Compliance and security | 15% | Industry attestations, audit logs, data residency | | |
| Industry expertise | 10% | Proven results in your sector | | |
| Validation | 5% | Performance in the 30-day trial | | |
| Future-proofing | 5% | Support for standards, and enough financial runway | | |
| **Score** (weight × score, added up) | | | | |

**The cost check.** A pilot's bill is not the production bill. The lesson's multiples of the pilot's cost:

| Stage | Multiple of the pilot's cost | Your number |
|---|---|---|
| 10-user pilot (months 1 to 2) | 1× | |
| 100-user deployment (months 3 to 5) | 8 to 12× | |
| 1,000-user enterprise (months 6 to 14) | 50 to 80× | |

`python tools/score.py vendors …` and `python tools/score.py scale …` do both sums. See [`docs/SCORING.md`](../docs/SCORING.md).

**Two quick filters.** Is the "agent" on sale really an agent, or a chatbot at agent prices? Does the vendor use its own AI for its own most critical processes?

## 3 · The contract terms you will not sign without

Negotiate the exit while you still have leverage.

| Term | The lesson's line | In our contracts today? | What we will require |
|---|---|---|---|
| **Exit clause** | Terminate on 30 days' notice, with export of your data | | |
| **Data ownership** | You own all data and all outputs | | |
| **Price protection** | Annual increases capped at 10% | | |
| **SLA guarantees** | 99.5% uptime, with credits when it is missed | | |
| **Escrow** | Access to source code and models if the vendor fails | | |
| **Parallel testing** | The right to evaluate competing solutions | | |
| **Audit rights** | Annual security and compliance audits | | |
| **Liability caps** | Reasonable limits, with carve-outs for data breaches | | |

**Lock-in red flags to look for:** proprietary data formats; custom APIs with no standard alternative; training data that cannot be exported; contracts that restrict parallel evaluation; pricing that penalises using more than one vendor.

**The renewal rule** (one sentence): 

> The lesson's version: no AI contract renews without a fresh evaluation and a tested exit.

## 4 · The vendor register

One register, owned by the hub, reviewed whenever anything comes up for renewal.

| AI vendor | What depends on it | Renewal date | The cost of leaving (money and time) | The alternative we have tested |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**How we stay able to switch** (tick what is true today, and write what you will change):

- [ ] Every AI call goes through a layer that standardises inputs and outputs, so switching vendors is a configuration change
- [ ] We keep active relationships with at least three vendors for each critical function
- [ ] We run regular comparisons that tell us when it is time to switch
- [ ] Our systems keep working when the preferred vendor fails
- [ ] Our training data, prompts and configurations are vendor-agnostic

## What a good entry looks like

- **Every "wait" has a date or a signal.** Without one it is a way of not deciding.
- **Every "build" names what stays yours.** Usually the data, the evaluation set and the integrations. Not a foundation model.
- **The evaluation has an owner and a stopping score.** "We will assess vendors carefully" is not a position.
- **The register has no blanks in the last two columns.** If you do not know what leaving costs, that is the first job.

## What the reviewer will press on

- Whose plan is this, ours or the vendor's? (This is one of the four questions at the defence.)
- Which contract renews next, and what happens if you do nothing?
- If your main vendor suspended access tomorrow, how long would you be down?
- You said "build". Why is that an advantage, and not just a preference?
- You said "wait". What exactly are you waiting for?

**Practise it first.** [Mission 3 · The renewal](https://study.modernaipro.com/learn/sim/tessaly-renewal) is a live negotiation before a contract auto-renews.

Filled by ____________ · checked by my pair ____________ · date ________
