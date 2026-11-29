# AI Strategy Charter · Tarnwick Home Services

> **This is a worked example. Tarnwick Home Services does not exist.** The company, its people and every figure about it are invented for teaching. They are example values, not data. Any likeness to a real organisation or person is a coincidence.
>
> The thresholds are not invented. The 70% readiness line, the 7.0 and 4.0 scoring lines, the 8.0 and 6.0 vendor lines, day 10 against day 100, the 60% usage warning, the cost multiples, the contract terms and the 90-day markers all come from the Level 6a lessons. [`docs/NUMBERS.md`](../docs/NUMBERS.md) lists where each one is taught.
>
> Read it for the standard, not the answers. Your organisation will need different positions.

| | |
|---|---|
| **The P&L this charter covers** | Repair and Service Plans, the division that repairs and services home heating |
| **Prepared by** | Farah Okonkwo, Director, AI Programme |
| **Executive sponsor** | Ingrid Solheim, Chief Operating Officer |
| **Named leader** | Farah Okonkwo, full time on this charter |
| **Period the charter covers** | 18 months from approval |

**The division in one paragraph.** 1,900 staff: 1,100 field engineers, 260 contact-centre agents, 60 planners and dispatchers, and 480 others in depots, parts, the office and leadership. About 1.1 million home visits a year, of which 420,000 are repairs. Fourteen depots.

## 1 · The portfolio, and what we left out

**The initiatives we will fund, in sequence.**

| Position | Initiative | Vanity or sanity | Score | Cost per task | Expected value at full rollout | Why it sits here |
|---|---|---|---|---|---|---|
| 1 | **Job write-up assistant.** The engineer talks through the visit. The assistant drafts the job report and the customer's summary. The engineer corrects and signs. | Sanity | 8.2 | $0.14 per write-up, measured in the vendor trial | About 48,800 more completed visits a year with the same engineers, worth about $2.9M | Highest readiness. Every engineer does it after every visit. Feedback is immediate: the engineer reads the draft on the doorstep. |
| 2 | **Right part first time.** Before a repair visit, tell the engineer which parts the job most likely needs. | Sanity | 7.3 | $0.06 per suggestion, measured in the earlier pilot | About 21,000 fewer second visits a year, worth about $2.0M | The biggest cost line, but it is not ready. The parts catalogue must be cleaned first. It starts when the data gate is passed. |
| 3 | **Booking assistant.** Already live. It books and moves visits by chat and phone. | Sanity, but unproven | 6.5 | $1.48 per booking it completes, against $3.90 for an agent | $1.8M a year as reported. Unproven until repeat contacts are measured | A mundane, daily, operational job, so we call it sanity. But its only target was a proxy. It continues under conditions: we measure it properly and renegotiate before it renews. No new money. |

How the values were worked out. *Write-up assistant:* a write-up takes 12 minutes today and we target 5. We count only the time that turns into visits: 4.5 to 4.7 completed visits per engineer per day, over 222 working days and 1,100 engineers, at a contribution of $60 a visit. *Right part first time:* the lab promised a first-time fix rate of 80%. We plan on 76%, up from 71%. Five points on 420,000 repairs is 21,000 second visits, at $95 a visit. *Booking assistant:* 744,000 bookings a year completed with no agent, at $2.42 less than an agent costs.

How the scores were reached (five factors from the lesson, each scored 0 to 10; worksheets in [`example/worksheets/`](./worksheets)):

| Initiative | Score | Reads as |
|---|---|---|
| Job write-up assistant | 8.2 | sanity (above 7.0) |
| Right part first time | 7.3 | sanity (above 7.0) |
| Booking assistant | 6.5 | in between (the lesson names no band here) |
| Dispatch agent | 4.5 | in between (the lesson names no band here) |
| Warmth Coach | 3.7 | vanity (below 4.0) |

**What waits, and what it waits for.** A **dispatch agent** that plans every engineer's day on its own. It scores 4.5. It is an agent, and we have not yet shown that simpler AI works here on our own data. We reopen it when Right part first time has been in production for six months on clean parts data, or at the 12-month review of this charter, whichever comes first.

**What we are deliberately not doing, and why.**

| Not doing | Why |
|---|---|
| **Warmth Coach**, the energy-advice feature in the customer app. We stop it on approval. | It is a vanity project and we say so. It was launched with a press release and paid for by marketing. No P&L line was ever named. Weekly users fell from 4,100 in week 2 to 600 in week 14. Usage on day 100 is below usage on day 10. It has no operational use case to hand over to. Stopping it frees $140,000 a year. |
| **AI screening of engineer job applicants**, proposed by a vendor. | Hiring is in the top risk tier. We could not explain a rejection to the person it affects. Our risk appetite (section 6) rules it out. |
| **Any new initiative, or any new depot**, before the day-100 read on the write-up assistant. | Scope. Two functions, three initiatives, five measures. |

**Where the organisation stands on the four readiness gates.**

| Gate | Weight | Your score | Evidence |
|---|---|---|---|
| Cultural foundation | 35% | 75 | Leaders use the tools themselves. No commitment on jobs has been made yet. |
| Technical infrastructure | 25% | 80 | One job system and one contact platform. Both can export data. |
| Process maturity | 25% | 65 | The parts catalogue has duplicate codes. Job write-ups differ by depot. |
| Change capability | 15% | 70 | One large rollout done well (tablets for engineers). No named change lead. |
| **Overall** | 100% | **73.0** | at or above the 70% line. Lowest score: process maturity. |

We are above the lesson's 70% line, but not by much. The first 90 days go on the weakest gate: one write-up format for all depots, and the parts catalogue clean-up.

## 2 · Kill conditions, per initiative

Days are counted from the start of each pilot unless the row says otherwise.

| Initiative | Signal | Threshold | Read on | Who calls it | Consequence |
|---|---|---|---|---|---|
| **Job write-up assistant** | *If not used:* the share of pilot engineers' visits that are written up with the assistant | The share on day 100 is below the share on day 10, or it is below 60% for any full week after day 30 | Day 100 | Dev Ramaswamy, Head of Field Operations, who holds the budget | Below: stop, and give the vendor 30 days' notice. At or above: go from 10 engineers to 100. |
| | *If used, and it crosses a line:* cost per write-up | Above $0.25, averaged over a month (measured today: $0.14) | The first working day of each month | Dev Ramaswamy | First month: cap and fix. Second month running: stop. |
| | *If used, and nothing moves:* completed visits per engineer per day | Up by less than 0.1 on the baseline of 4.5 | Day 180 | Dev Ramaswamy | No rollout beyond 100 engineers. The time saved went somewhere else, and we find out where first. |
| **Right part first time** | *Before it starts:* duplicate part codes in the catalogue | Above 2% of codes | Month 6 from approval | Dev Ramaswamy | The pilot does not start. The clean-up continues for one more quarter, then the initiative stops. |
| | *If it does not work:* first-time fix rate in the pilot depot | Less than 3 points above that depot's own baseline of 71% | Day 120 | Dev Ramaswamy | Stop. The clean catalogue stays; it is worth having either way. |
| | *If used, and it crosses a line:* the value of stock carried per van | Up by more than 5% on baseline | Day 120 | Dev Ramaswamy | Fix: engineers are carrying parts "just in case", and the cost has moved to stock. |
| **Booking assistant** | *If it is used but is not working:* customers who contact us again within 7 days of a booking the assistant completed, against bookings an agent completed | More than 5 points higher for the assistant | Day 60 from approval | Carys Bevan, Head of Customer Contact | Those booking types go back to agents. |
| | *The vendor side:* an exit clause, export of our data and a price cap, all in writing | Not agreed 30 days before the renewal date | 30 days before renewal | Carys Bevan, with Farah Okonkwo | We do not renew. We move to the alternative we have shadow-tested. |
| | *Savings booked early* | Any proposal to cut a contact-centre role on the strength of the assistant | Not before the day-60 read | Ingrid Solheim | Refused until the number is read. |
| **Warmth Coach** | Usage on day 100 against day 10 | Below | Already read: 600 against 4,100 | Ingrid Solheim, because marketing never named an owner | Stop on approval. |

## 3 · Build, buy or wait, per initiative, with reasons

| Initiative | Build, buy or wait | The reason | If "wait": what reopens it |
|---|---|---|---|
| Job write-up assistant | **Buy** | Drafting a report from speech is a proven, commodity capability. Vendors compete on results. Nothing about it is special to us. | |
| Right part first time | **Build** the data and the test set. **Buy** the model access. | Fifteen years of which part fixed which fault on which boiler is ours, and no vendor has it. That history and the test set built from it stay ours whichever model we use. We do not build a model. | |
| Booking assistant | **Buy**, and renew only with an exit | It is bought already. The question is the contract, not the tool. | |
| Dispatch agent | **Wait** | It depends on agent capability we have not proven here, and on parts data we do not yet trust. | Six months of Right part first time in production on clean data, or the 12-month review, whichever is first |

**The evaluation we require before any AI contract is signed.** The hub runs it, on our own job and contact data, for 30 days: risk mapping in days 1 to 5, a proof of concept on real data in days 6 to 15, performance on at least 700 test cases in days 16 to 25, and a go or no-go in days 26 to 30. A score below 6.0 on the lesson's eight dimensions stops the purchase. A score between 6.0 and 8.0 needs the business owner's reason in writing. Production pricing is agreed before any pilot starts.

| Vendor | Score | Reads as |
|---|---|---|
| Write-up vendor A | 8.2 | strong candidate (8.0 and above) |
| Write-up vendor B | 6.8 | in between (the lesson names no band here) |
| Booking vendor (current) | 5.1 | consider alternatives (below 6.0) |

**The cost check for the write-up assistant.** The 10-engineer pilot is quoted at $9,000. Using the lesson's multiples, we plan for $108,000 at 100 engineers and $720,000 at full rollout (the lesson's 1,000-user multiple). We budget the top of each range: $837,000 in all.

**The contract terms we will not sign without.** The lesson's eight: exit on 30 days' notice with export of our data; ownership of all data and outputs; annual price increases capped at 10%; 99.5% uptime with credits; escrow; the right to test competitors in parallel; annual audit rights; liability caps with a carve-out for data breaches. The current booking contract has two of the eight.

**The renewal rule.** No AI contract renews without a fresh evaluation and a tested exit. Nothing renews automatically.

**The vendor register** (owned by the hub)

| AI vendor | What depends on it | Renewal date | The cost of leaving | The alternative we have tested |
|---|---|---|---|---|
| Booking vendor (current) | 31% of 2.4 million booking contacts a year | Month 5 of this charter. It renews automatically today. | Not known. Conversation history is held in the vendor's own format. An estimate is due by day 45. | None today. Two alternatives go into shadow test from day 30. |
| Write-up vendor A | Job reports for the pilot engineers | 12 months from signature. No automatic renewal. | 30 days' notice. Signed reports are stored in our own job system. | Vendor B, scored 6.8 |
| Model access for Right part first time | Part suggestions | Yearly | A configuration change and about two weeks of re-testing, because every call goes through our own layer | A second model provider, run in parallel on the test set |

## 4 · The operating model, and who holds human sign-off

**The shape, and the line.** Today we are federated, by accident. Each function bought its own, and a four-person innovation lab sits under IT. Under this charter we are **hub-and-spoke**. The hub is three people from the lab. It reports to the Chief Operating Officer, not to IT, because operations is the function closest to the consequences.

| The hub holds | The spokes hold (Field Operations, Customer Contact) |
|---|---|
| Vendor contracts and exit terms | Which problem to solve |
| Access to data | How the workflow changes |
| The 30-day evaluation | Training and adoption |
| Risk tiers, and who signs at each | The P&L line, and the person accountable for it |
| The register of every initiative and its kill condition | |

**Owners, budget and sign-off, per initiative**

| Initiative | Business owner | Technical owner | Risk owner | Budget today | The person who signs off on its decisions |
|---|---|---|---|---|---|
| Job write-up assistant | Dev Ramaswamy, Head of Field Operations | Peter Lindqvist, Head of IT | Amara Nwosu, General Counsel | Innovation fund, for the pilot only | The engineer who made the visit signs every report. Nothing is filed unsigned. |
| Right part first time | Dev Ramaswamy | Peter Lindqvist | Amara Nwosu | Innovation fund | The engineer decides what goes in the van. The suggestion is only a suggestion. |
| Booking assistant | Carys Bevan, Head of Customer Contact | Peter Lindqvist | Amara Nwosu | Customer Contact operating budget | The team leader on shift. They can pull any type of booking back to agents at once. |

**The budget rule.** A pilot may run on the innovation fund. Nothing goes into production until the business owner takes it onto their own operating budget. If no business unit takes it within 60 days of a successful pilot read, it stops.

**Where gain and cost land.** The write-up assistant saves engineers' time and adds checking work for the six-person office review team. Both sit under Field Operations, so one owner sees both.

**The lifecycle, with a decision-maker at each gate**

| Intake | Pilot | Production | Operate | Retire |
|---|---|---|---|---|
| Farah Okonkwo runs the lesson's five-question rapid screen. | The business owner reads the kill condition on its day. | Peter Lindqvist signs the deployment checklist. Amara Nwosu signs the tier. The business owner takes it onto an operating budget. All three, or it does not go live. | Users are tracked in real time. Depot and team managers review weekly. Ingrid Solheim reviews monthly. | Tomasz Wrona, Finance Director, compares predicted with actual results six months after go-live. |

**Who may switch a system off, and what replaces it.** The business owner, without a meeting. A depot manager may switch the write-up assistant off for their own depot. What replaces each system is the process it replaced: typed reports, the planner's judgement, agents on every booking. We keep those processes working until the six-month review.

## 5 · The workforce and change plan

**The literacy pyramid**

| Level | Who (role and headcount) | Hours | Paid time? | By when |
|---|---|---|---|---|
| Foundation · AI literacy | All 1,900 staff | 3 | Yes | Month 6 |
| Level 2 · Prompting | 1,360 frequent users: 1,100 engineers and 260 agents | 6 | Yes | Before each group's rollout |
| Level 3 · Integration | 40: planners, analysts and IT staff | 30 | Yes | Month 9 |
| Level 4 · Development | 6 specialists in the hub and IT | 120 | Yes | Month 12 |
| Peak · Strategy (leadership) | 14: the executive team and depot managers, the sponsor included | 8 | Yes | Month 1, before anyone else |

That is about 15,900 paid hours. Leaders go first.

**The redesigned role, per initiative**

| Initiative | Role | Tasks removed | Tasks sped up | Tasks added | The metric the person is measured on | The review step that catches the AI's mistakes |
|---|---|---|---|---|---|---|
| Job write-up assistant | Field engineer (1,100) | Typing the report from memory at the end of the day | The customer's summary; the list of parts used | Reading and correcting the draft before signing | Was: visits closed. Now: visits completed, with the report accepted at office review | The engineer signs. The office review team samples 1 in 20. The safety check record is always completed by hand. |
| Right part first time | Field engineer; parts planner (60) | The planner guessing parts from a one-line job title | Loading the van | Senior engineers label which part fixed which fault. Twelve become lead engineers for parts data, a new role with a pay premium. | First-time fix rate | The engineer can ignore the suggestion and says why in one tap. Planners review those reasons weekly. |
| Booking assistant | Contact-centre agent (260) | Simple bookings and changes | | Picking up what the assistant hands over, with the whole conversation in front of them. Calling back customers after a failed booking. | Was: calls handled per hour. Now: bookings with no repeat contact within 7 days | The team leader on shift reads handed-over conversations daily. |

The engineer's job description changes. It now says "reviews and signs AI-drafted job reports".

**Adoption measures beyond logins.** All baselines are taken before launch.

| The question | Our measure | Baseline |
|---|---|---|
| Is it still used, and by whom? | The share of visits written up with the assistant, by depot, each week after day 30 | None yet. Day 10 of the pilot is the reference. |
| Did the work change? | Minutes per write-up. Completed visits per engineer per day. First-time fix rate. | 12 minutes, timed on 200 visits. 4.5 visits. 71%. |
| Where did the cost land? | Reports rejected at office review. Stock carried per van. Repeat contacts within 7 days. | Taken in the 30 days before each launch |
| Are people better off? | Days from training to a first unaided write-up. Suggestions from engineers each month. Lead-engineer roles filled. | Zero today |

**The measure engineers would call theirs:** the share of reports finished after the shift has ended. Today it is 38%.

**The sponsorship ask**

| | |
|---|---|
| The timeline to a measured result | The first measured result on day 100 of the write-up pilot. A positive return on the whole programme at month 18, not month 6. |
| The named leader | Farah Okonkwo, full time, reporting to the Chief Operating Officer |
| The scope the sponsor will defend | Two functions, three initiatives, five measures. The five the sponsor sees: the share of visits written up with the assistant, completed visits per engineer per day, the first-time fix rate, repeat contacts within 7 days, and cost per task. Owners watch more than that, but the sponsor's report does not grow. No new initiative and no new depot before the day-100 read, however well the pilot goes. |
| The commitment to the people whose work changes | No AI-driven layoffs for the 18 months of this charter. No contact-centre role is cut on the strength of the assistant before its repeat-contact number is read. All training is on paid time. Ingrid Solheim says this herself, to every depot, in the first 30 days. |

**The sponsor map, per initiative**

| Initiative | Signer | Owner | Champions (by name) | Cost-bearers |
|---|---|---|---|---|
| Job write-up assistant | Ingrid Solheim | Dev Ramaswamy | Gwen Paton, senior engineer, 19 years, and two engineers she picks | The office review team, who check more reports. Depot managers, who release the training hours. |
| Right part first time | Ingrid Solheim | Dev Ramaswamy | Gwen Paton and the senior engineers who label the history | The parts team, who clean the catalogue. Planners. |
| Booking assistant | Ingrid Solheim | Carys Bevan | Joel Achterberg, team leader | Agents, who now get only the hard cases and the call-backs |

What each gains, loses and is asked for is on sheet 06 of the working file. One example: the office review team gains nothing at first and gets more to read. We ask them to tell us within a week if rejected reports rise, and we give them the right to pause a depot.

**The resistance we expect, and the intervention we will fund**

| Initiative | Pattern | From whom | Intervention |
|---|---|---|---|
| Job write-up assistant | Quality scepticism, then the learning curve | Engineers: "it is quicker to type it myself" | Two weeks of paid learning time with no visit targets for pilot engineers. Before-and-after timings shown each week. A fix shipped from engineers' feedback every week, and announced. |
| Right part first time | The expertise threat | Senior engineers, who know the parts by heart | They label the history and lead the training. The tool credits them: "suggested from fixes on this model by the north depot". The lead-engineer role and its premium. |
| Booking assistant | The control loss | Team leaders | Recommendations first. Team leaders hold the switch for each type of booking. Every hand-over is logged. |

**The first 90 days**

| | Days 1 to 30 | Days 31 to 60 | Days 61 to 90 |
|---|---|---|---|
| **Narrative** | Ingrid Solheim visits depots and makes the commitment on jobs in person. | Gwen Paton shows her own before-and-after timings, the bad days included. | Pilot engineers present to the next two depots. |
| **Capability** | Leaders complete their 8 hours. Pilot engineers train inside real visits. | Peer mentoring: each confident engineer is paired with a hesitant one. | Level 2 training opens for the next 100 engineers. |
| **Feedback** | A weekly three-question pulse. A direct line from engineers to the hub. | Workflow changes made from that feedback, and published. | The pulse results go to the sponsor's monthly review. |
| **Marker** | 40% of target users complete initial training | 25% of users report at least one productivity improvement | 60% adoption with measurable productivity gains |

**The dip.** In days 31 to 60, visits per engineer will fall in the pilot depot while people learn. We have told the sponsor to expect it, and the day-45 report says so on its first line.

## 6 · Risk tier and accountability, per initiative

**Our risk appetite.**

1. AI may draft, summarise and suggest for our own staff, using internal data in approved tools, when a named person reviews the result before it reaches a customer or a record.
2. AI may speak to a customer, or change a booking, a price or a stock level, only in a system whose risk owner has signed for its tier, and where a person on shift can take over.
3. AI may not make or rank decisions about hiring, pay or discipline, may not decide what a customer is owed, and may not write or change a safety check record.

Ingrid Solheim states it. The executive team signs it before any initiative is approved.

**The policies that follow.**

| Data class | Our examples | Tools approved for it |
|---|---|---|
| Public | The price list, the service area | Any |
| Internal | Job notes with no customer details, the parts catalogue | The approved enterprise assistant |
| Confidential | Customer names, addresses and payment status | Only systems in our own private cloud |
| Restricted | Card details, staff records, safety check records | No AI system without Amara Nwosu's written approval |

- **Personal accounts.** No customer or staff data goes into a personal AI account. Every member of staff gets the approved enterprise assistant by day 30, so the sanctioned route exists before the rule is enforced. We do not know how many people use personal accounts today. A survey by day 30 will tell us.
- **Teaching the classes.** The four classes are the first hour of the foundation level.
- **The exposure plan.** Written and rehearsed by day 60, before the first incident.

**What each tier triggers**

| Tier | Who must sign before launch | Who can stop it | Review | Explainable to the person affected? |
|---|---|---|---|---|
| High | Amara Nwosu and Ingrid Solheim | Amara Nwosu | Every quarter | Yes, always |
| Medium | Amara Nwosu | The business owner, or the manager on shift | Every six months | Yes, on request |
| Low | The business owner | The business owner | Yearly | No |

**Tier and accountability, per initiative**

| Initiative | Tier | Why | The one accountable executive | Who can switch it off |
|---|---|---|---|---|
| Job write-up assistant | Low | It drafts and edits text that a person signs. The safety check record is kept out of it. | Dev Ramaswamy | Dev Ramaswamy, or a depot manager for their depot |
| Right part first time | Medium | It shapes what stock is bought and carried. The lesson puts supply-chain optimisation in the middle tier. | Dev Ramaswamy | Dev Ramaswamy |
| Booking assistant | Medium | It answers customers directly, and can promise a time or a charge that we then have to honour. | Carys Bevan | Carys Bevan, or the team leader on shift |

Nothing in the portfolio is in the high tier. The one high-tier proposal, applicant screening, is left out in section 1.

**The five accountability requirements, for the booking assistant.** *Decision rights:* the assistant may book and move visits; only an agent may waive a charge. *Override:* the team leader pulls a booking type back to agents and records the reason. *Audit trail:* every conversation and every hand-over is kept for 24 months. *Error correction:* a customer told something wrong is called back by an agent within one working day, and what the assistant promised is honoured. *Performance monitoring:* Carys Bevan reads repeat contacts within 7 days every week.

**When something goes wrong.** A data exposure goes to Amara Nwosu. An operational failure goes to Peter Lindqvist. A vendor failure goes to Peter Lindqvist and the hub. A budget overrun goes to Tomasz Wrona. Ingrid Solheim holds the final decision in every case.

## Appendix · The evidence base

The three efforts this charter was built from.

| Effort | Owner | Budget | What it was meant to move | Where it stands | The lens that stalled it, or the failure it is most exposed to |
|---|---|---|---|---|---|
| **Right part first time** | The innovation lab. No business owner. | Innovation fund. $480,000 spent. | Second visits on repairs. The first-time fix rate, from 71% to 80%. | A pilot in one depot began 14 months ago and stalled 7 months ago. | **Data**, then ownership. The pilot ran on a hand-cleaned list of 300 parts. The real catalogue has 9,000, about one in nine of them duplicates. Everyone blamed the model. |
| **Booking assistant** | Carys Bevan | Customer Contact operating budget. $1.1M a year. | Cost per booking contact. The stated target was "30% of bookings with no agent". | In production for 14 months. It completes 31% of bookings. | Not stalled, and not proven. Its target was a **proxy metric**: nobody measured whether the customer had to contact us again. It is also exposed to savings booked early, and to its vendor. |
| **Warmth Coach** | "Marketing". No named person, which is a finding. | Marketing. $310,000 spent, $140,000 a year to run. | Never stated. | Live for 9 months. Weekly users: 4,100 in week 2, 600 in week 14. | **Volume**, and ownership. Nobody needed it daily. The explanation given was that customers were not ready. |

The ask (money, people and time) is on page one of the [two-page summary](./tarnwick-two-page-summary.md).

## Sign-off

| | Name | Date |
|---|---|---|
| Author | Farah Okonkwo | |
| Pair (attests the charter after the defence) | | |
