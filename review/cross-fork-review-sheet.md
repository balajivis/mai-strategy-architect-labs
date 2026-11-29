# Cross-Fork Review Sheet

*For the Level 6b (Solutions Architect) peer who reviews a Level 6a charter. One sheet per charter.*

You are the peer from production. The panel plays the sponsor and asks whether the charter should be funded. You ask one thing only:

> **Where does it break in delivery, and who owns the fix?**

The presenter is a strategist. They do not owe you an architecture, an eval suite or an approval flow. They do owe you two things for every initiative: where it can fail, and the name of the person who owns it when it does.

| | |
|---|---|
| **Charter** (organisation) | |
| **Presenter** | |
| **Reviewer** | |

## Before the questions: read the two pages

You have about three minutes. Read the two-page summary on the [Charter Defence page](https://study.modernaipro.com/defence), or on paper. Mark the initiative you think is most likely to break.

## One row per initiative

| Initiative | Where it breaks in delivery | Did the presenter already know? | Who owns the fix (a name) | The signal that would show it early |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

## Where to look

These are the places the lessons say an AI effort breaks once people use it. Pick the two or three that fit the charter in front of you. Do not ask all of them.

**After it scales**

| Kind of failure | A question to ask | What would catch it |
|---|---|---|
| **Cost** | What does one task cost, and what happens to the bill at ten times the users? | Cost per outcome against a baseline, and a cap |
| **Proxy metric** | Which number will the team be praised for? Can it rise while the outcome stays flat? | An outcome measure chosen before the start |
| **Savings booked early** | Has anyone already counted a saving, or planned a cut, before volume and quality were read? | No role is cut until a date set in advance |
| **Public quality** | What does it do on its worst cases, not its average? Who picks up when it fails? | The error rate on the worst cases, and a human fallback |
| **Security** | What can it reach that the task does not need? | Least access, and backups it cannot reach |
| **Compliance and risk** | Who is allowed to use it, and who decided? | Access decided by role before the rollout, with a named owner |
| **Vendor** | If the vendor suspends access or changes its price, how long are you down? | An exit plan, a second supplier, terms and region checked |

**At the production gate.** The lesson's deployment checklist. A system that fails any one does not go to production.

- [ ] Reliable under variable load
- [ ] A bounded, forecastable cost per task
- [ ] Consistent latency
- [ ] A traceable path for every decision
- [ ] Graceful degradation
- [ ] Human escalation for high-stakes decisions

For each one the charter depends on, ask: who checks this, and at which gate?

**Between the pilot and the real feed**

- The pilot ran on a hand-cleaned sample. What does the real feed look like, and who cleans it?
- The lesson's cost multiples: a 100-user deployment costs 8 to 12 times the 10-user pilot, and a 1,000-user rollout 50 to 80 times. Is that in the ask?
- The lesson assumes 10 to 15% performance degradation a year without retraining. Who notices, and who retrains?
- Is there a layer between the vendor and the business logic, so that switching is a configuration change?

**For anything an agent does on its own.** From the optional delegation reading: Is each piece of work verifiable? Does the agent get only the access its task needs? Is monitoring matched to the risk? Is there a rule for when a failure stops the work and reaches a person? Is the work verified before anyone signs it off?

## What you write on the Charter Defence page

On the Charter Defence page, every panel member gives the presenter a score on each of the sponsor's four questions and writes two notes. If you are on the panel, fill them in there. If you are reviewing on paper, use the table below and hand it to the presenter.

| The sponsor's question | 0 · No answer | 1 · Weak | 2 · Adequate | 3 · Strong |
|---|---|---|---|---|
| **Scope**: What stops this growing before it works? | | | | |
| **Vendor**: Whose plan is this, ours or the vendor's? | | | | |
| **People**: What happens to the people whose work changes? | | | | |
| **Measurement**: How will I know it is working, and what would make you stop? | | | | |

**What holds** (what you would fund as it stands):



**Where it breaks, and who owns the fix** (this one is yours to ask):



## How to be useful

- **Ask about one initiative at a time.** "Your second initiative: what happens when the feed is late?" is better than "have you thought about reliability?"
- **Take a name as a good answer.** "Our head of field operations owns that, and she reads it weekly" is what you are looking for.
- **Do not redesign it.** If you want to explain how you would build it, write it in the note. The questions are short.
- **Say what would survive.** The presenter leaves with a revision list. Give them one thing to keep as well.

A note for the other direction: when a 6a peer sits in on your own architecture review, they will ask what a business sponsor would ask. What is this for, what does it cost if it goes wrong, and who is accountable?
