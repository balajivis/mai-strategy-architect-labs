# 03 · The AI Operating Model

*Day 2. Fills charter section 4.*

Lesson: [The AI Operating Model](https://study.modernaipro.com/learn/lessons/l6a-operating-model)

Every organisation that uses AI already has an operating model. Often nobody designed it. On this sheet you design yours: where AI capability sits, who funds and owns each initiative, how a use case gets in and gets out, and who can say no.

## 1 · The shape

| Shape | How it works | How it fails |
|---|---|---|
| **Centralised** | One team builds, buys and runs AI for everyone. | Distance. Requests queue up. The business gets systems it did not ask for and does not own. |
| **Federated** | Each business unit funds and builds its own. | Nobody sees the whole portfolio. Vendors are duplicated. Pilots cannot be compared or stopped. |
| **Hub-and-spoke** | A small hub owns what must be shared. Spokes in the business own the use case and the outcome. | The line between hub and spoke is left vague, and both claim the same thing. |

**Our shape today** (the one nobody designed): 

**Our shape under this charter:** 

**Who leads the highest-stakes initiative**, and why that function (the one closest to the consequences): 

## 2 · The line between hub and spokes

Write each item on one list only. If something ends up on both, decide now.

| The hub holds (what must be the same everywhere) | The spokes hold (what must be close to the work) |
|---|---|
| Vendor contracts and exit terms | Which problem to solve |
| Access to data | How the workflow changes |
| How initiatives are evaluated | Training and adoption |
| Risk tiers, and who signs at each tier | The P&L line, and the person accountable for it |
| The register of every initiative and its kill condition | |
| *Yours:* | *Yours:* |

**Where the hub reports** (a role, not a department): 

## 3 · Three owners per initiative, and the budget

| Initiative | Business owner (accountable for the P&L outcome; holds the kill condition; never the builder) | Technical owner (runs it in production: reliability, cost, monitoring, the vendor day to day) | Risk owner (sets the risk tier; holds the human sign-off for that tier) | Budget it sits on today |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

**The budget rule.** Exploratory work can start on an innovation budget. Nothing goes into production until the business unit that benefits takes it onto its own operating budget.

| | |
|---|---|
| **When an initiative moves to an operating budget** (the gate) | |
| **What happens if no business unit will take it** | |
| **Where the gain lands, and where the cost lands** (they should land with the same team) | |

## 4 · The lifecycle: a way in and a way out

Name one decision-maker at each gate. A role and a name, not a committee.

| Gate | The test | Who decides here |
|---|---|---|
| **Intake: the rapid screen** | Five pass/fail questions. Can the problem be explained to the CFO in under 30 seconds? Does the process cost at least $100K a year today? Can success be measured through system logs, not surveys? Is the technology proven in similar enterprise environments? Is ROI positive within 18 months on conservative estimates? A proposal that fails any one needs detailed justification. | |
| **Pilot** | Bounded in time, on real data, with the kill condition from sheet 02, read on its date by the business owner. | |
| **Production: the deployment gate** | Reliable under variable load. A bounded, forecastable cost per task. Consistent latency. A traceable path for every decision. Graceful degradation. Human escalation for high-stakes decisions. A system that fails any one does not go to production. | |
| **Operate** | Three tiers of review: end users tracked in real time, managers weekly on performance and business impact, executives monthly on strategic value and ROI. | |
| **Retire** | A system in production still has a kill condition. A review six months after go-live compares predicted results with actual ones. The lesson assumes 10 to 15% performance degradation a year without retraining. | |

| | |
|---|---|
| **Who may switch a system off** | |
| **What replaces it when they do** | |

## 5 · Human sign-off

Sign-off means the power to say no. Start with recommendations, not decisions, and keep human override with an audit trail.

Draft your tiers here. You finish them on sheet 07.

| Tier | The lesson's examples | The role that signs | The role that can stop the system |
|---|---|---|---|
| **High** (high explainability required) | Hiring and promotion; loan and credit decisions; medical diagnosis and treatment; legal document analysis and contract interpretation | | |
| **Medium** | Marketing and content personalisation; customer-service routing and responses; supply-chain optimisation; risk assessment and fraud detection | | |
| **Low** | Content generation and editing; translation; image recognition and categorisation; routine data processing | | |

For each tier, answer the five accountability questions: Who makes the final decision when AI recommends? How do humans override it? What audit trail is kept? How are errors corrected? How is the quality of decisions monitored over time?

**Sign-off, per initiative** (this is the row the charter carries):

| Initiative | The person who signs off on its decisions | Can that person also stop it? |
|---|---|---|
| | | |
| | | |
| | | |

## What a good entry looks like

- **The business owner is the person whose P&L line moves.** Not the team that builds it.
- **Every gate has one name.** Including the last gate. An initiative with no way out becomes a permanent line item.
- **The person who signs can stop it.** If they cannot, you have built what the optional reading calls a moral crumple zone: someone who takes the blame without real control.
- **The money changes hands at a gate.** If an initiative is still on an innovation or marketing budget in production, say why.

## What the reviewer will press on

- Who would fight this shape hardest, and what will you say to them?
- This item is on the hub's list. Why is it not the business unit's?
- Who pays for this initiative today? Is that the person who decides what it is for?
- Who can switch it off on a Sunday night?
- What happens to an initiative that no business unit will fund?

**Practise it first.** [Mission 2 · Who owns AI here](https://study.modernaipro.com/learn/sim/tessaly-who-owns-ai) puts you in front of a CIO who wants everything under IT.

**Optional reading.** [Intelligent AI Delegation](https://study.modernaipro.com/learn/lessons/arvind-l6a-sat) gives the vocabulary for chains of delegation. It is not needed to fill this sheet.

Filled by ____________ · checked by my pair ____________ · date ________
