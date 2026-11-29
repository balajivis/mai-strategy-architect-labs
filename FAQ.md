# FAQ — Strategy Architect Kit

## The sheets

**Do I need to write code?** No. The nine sheets, the prep sheet and the review sheet are plain text. The two scripts in `tools/` are optional, and everything they do can be done by hand.

**The files end in `.md`. What do I open them with?** Any text editor. They are Markdown, which is plain text with a few marks for headings and tables. You can also paste a sheet into Word or Google Docs and work there. Nobody grades the formatting.

**Can I write the charter for my real employer?** Yes. That is the point. Rename the organisation and its people if you need to. Keep the numbers and the history true. Bring only what your employer would let you say in a classroom, and leave documents, contracts and customer data at work.

**I can find only one AI effort in my organisation.** Widen the scope until you can find three. Look at other divisions, at tools a team bought on a credit card, and at pilots that were quietly dropped.

**I cannot find out who owns an effort.** Write "unknown". The pre-work lesson says that is a finding in itself. The same goes for a P&L target nobody ever wrote down: write "never stated".

**Why must one effort be a stalled one?** A charter built only from successes has no evidence about what to stop. The stalled efforts are where the real reasons turn up.

**Is the worked example a real company?** No. Tarnwick Home Services is invented, with its people and all its figures. The thresholds in it are real: they come from the lessons, and [`docs/NUMBERS.md`](./docs/NUMBERS.md) lists them.

**How long should the charter be?** The lessons set no length for the charter. They do set one for the summary: two pages. On the Charter Defence page each of the four boxes holds up to 3,000 characters.

**The sheet and the lesson say different things.** The lesson wins. Tell your instructor so the sheet can be fixed.

## The numbers

**Where does "cost per task" come from?** From your Level 4 work. Level 6a uses those numbers to fund, sequence and stop initiatives. It does not teach you to calculate them again. If you have no measured number for an initiative, say so on the sheet. Do not guess one.

**How do I score a readiness gate from 0 to 100?** The lesson gives the four gates, their weights and the 70% line. It does not give a scoring guide for a single gate. Write one line of evidence beside each score, and agree the scores with your pair. The evidence is what a sponsor will ask about.

**My organisation scores below 70%.** Then say so. The lesson's rule is that an organisation below 70% should close its gaps before it begins. A charter whose first 90 days close the weakest gate is a stronger charter than one that hides the score.

**My initiative scores between 4.0 and 7.0.** The lesson names two lines: above 7.0 reads as sanity, below 4.0 as vanity. It does not name the band in between. Write down which factor is holding the score down, and what evidence would move it.

**Can a vanity project stay in the charter?** Yes, if you label it openly, give it a budget ceiling, and name the operational use case it must hand over to.

**Does a system that is already in production need a kill condition?** Yes. The operating-model lesson's last gate is retirement. Decide now who is allowed to switch it off, and what replaces it.

**Why do kill conditions count days from the start?** So that the condition still reads true if the start date moves. "Day 100" is a time. "By the end of the quarter" is an argument waiting to happen.

## The weekend

**Where is the sheet for the strategy interview?** There is none. The interview runs on the platform at [study.modernaipro.com/interview](https://study.modernaipro.com/interview). You get a memo, question the client, write the case on one page in five boxes, and defend it. It practises the same habits as the charter: a number, a date, and who checks it.

**Where are the JPMorgan and Moderna cases?** On the platform at [study.modernaipro.com/cases](https://study.modernaipro.com/cases). The kit has only a discussion sheet for them, in [`cases/`](./cases).

**Do the Tessaly missions feed my charter?** Not directly. They are practice on a company you have never seen, and each one tests the session it follows. The lesson says the missions must be passed on their own: a strong charter cannot make up for a mission that falls short.

**Who is my pair, and who is the cross-fork reviewer?** They are two jobs. Your pair rehearses with you, does the cold read, and attests the charter after the defence. The cross-fork reviewer is the peer from production, who asks where it breaks and who owns the fix. Your instructor will tell you who holds each.

**What do I give my Level 6b reviewer?** Your two-page summary, and [`review/cross-fork-review-sheet.md`](./review/cross-fork-review-sheet.md). The sheet tells them what to ask and what to write.

**The Charter Defence page shows nothing yet.** It opens when your instructor starts the defence. Draft your two pages on sheet 09 until then.

**What happens if the panel scores me low?** The lesson gives three chances in all for any signal that falls short: you retry with your pair's help, then with a coach.

## The optional tools

**Do I need them?** No. `tools/score.py` saves you three sums. `tools/cold_read.py` stands in for your pair when they are not around.

**`score.py` says "Fix this first".** It names the file, the row and the column. Usually a score is blank, is a word where it needs a number, or is outside the range. Readiness gates are scored 0 to 100. Initiative factors and vendor dimensions are scored 0 to 10.

**The readiness sheet is refused.** The `gate` column must hold exactly these four words, one per row: `culture`, `technical`, `process`, `change`. Start from `worksheets/readiness.csv` and do not rename them.

**401 from `cold_read.py`, and the key looks right.** The key and the base URL travel together. A `mai_` key needs `OPENAI_BASE_URL` set to the class proxy, which is the line already in `.env.example`. Check that your `.env` has both lines and that it sits in the kit's top folder. The script reads only that file.

**"The shared class lane is busy."** The class proxy is shared. The script waits 25 seconds and tries once more. Let it.

**Where does `cold_read.py` send my text?** To the class model, through the class proxy. Send only what you would say in the classroom. If your two pages hold anything you would not say aloud in class, use your pair.

**Does the cold read score my charter?** No. It tells you what a reader with three minutes could and could not repeat back. The panel scores the charter, and your pair attests it.

**Which model does it use?** The class model. The scripts send only the alias `mai`, and the proxy picks the model. You never name one.

**Python will not behave on this laptop.** Leave it. [`docs/SCORING.md`](./docs/SCORING.md) shows every sum by hand, and a spreadsheet does them as well.
