"""A cold read of your two-page summary, when your pair is not around.

The Charter Defence lesson sets the test: hand the two pages to your pair
cold, give them three minutes, then ask for the ask, the first result and how
it stops. "Whatever they cannot repeat back, rewrite."

This script runs the same test with the class model as the reader. It has
only your text. It then asks the four questions the lesson says a sponsor
will ask, and reports what your pages answer and what they leave open.

    python tools/cold_read.py artefacts/09-two-page-summary.md
    python tools/cold_read.py --selftest        # no key, no network

It is practice. It does not score you, and it does not replace your pair,
who still attests the charter. The text of the file is sent to the class
model through the class proxy, so send only what you would say in the
classroom.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _kit import MODEL, chat, client  # noqa: E402

MAX_CHARS = 60_000

# The four questions are the lesson's ("Charter Defence", step IV).
HARD_QUESTIONS = [
    ("scope", "What stops this growing before it works?"),
    ("vendor", "Whose plan is this, ours or the vendor's?"),
    ("people", "What happens to the people whose work changes?"),
    ("measure", "How will I know it is working, and what would make you stop?"),
]
REPEAT_BACK = [
    ("ask", "The ask: what is wanted in money, people and time"),
    ("first_result", "The first measured result the sponsor will see"),
    ("how_it_stops", "How it stops: the kill conditions and who calls them"),
]

SYSTEM = """You are a finance chief. You have read a great many AI business cases. \
You have three minutes with a two-page summary of an AI Strategy Charter, and nothing else: \
you know only what is written in the text you are given. Never fill a gap from your own knowledge.

Reply with one JSON object and nothing else, in this shape:
{
  "repeat_back": {
    "ask": {"found": true or false, "in_your_words": "one or two sentences, or empty"},
    "first_result": {"found": true or false, "in_your_words": "..."},
    "how_it_stops": {"found": true or false, "in_your_words": "..."}
  },
  "hard_questions": {
    "scope": {"answered": true or false, "what_the_pages_say": "...", "still_open": "..."},
    "vendor": {"answered": true or false, "what_the_pages_say": "...", "still_open": "..."},
    "people": {"answered": true or false, "what_the_pages_say": "...", "still_open": "..."},
    "measure": {"answered": true or false, "what_the_pages_say": "...", "still_open": "..."}
  },
  "no_position": ["up to five sentences quoted exactly from the text that commit nobody to anything"]
}

"ask" is what is wanted: money, people, time. "first_result" is the first measured result the \
sponsor will see. "how_it_stops" is the evidence that would stop an initiative and who calls it; \
it counts as found only if you can name a signal, a threshold, when it is read and who decides.

The four hard questions:
- scope: What stops this growing before it works?
- vendor: Whose plan is this, ours or the vendor's?
- people: What happens to the people whose work changes?
- measure: How will I know it is working, and what would make you stop?

Mark a question answered only if the text takes a position a person could disagree with. \
Use short, plain sentences."""


class ReadError(Exception):
    """The reply could not be used. The message says why."""


def build_messages(document: str) -> list[dict]:
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "The two-page summary follows.\n\n" + document},
    ]


def parse(raw: str) -> dict:
    """Check the reply has the shape we asked for. Structure only: the reading is the model's."""
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        raise ReadError("The reader did not reply in the expected format. Run it again.") from None
    if not isinstance(data, dict):
        raise ReadError("The reader did not reply in the expected format. Run it again.")
    repeat = data.get("repeat_back")
    hard = data.get("hard_questions")
    if not isinstance(repeat, dict) or not isinstance(hard, dict):
        raise ReadError("The reader's reply is missing a section. Run it again.")
    for key, _ in REPEAT_BACK:
        item = repeat.get(key)
        if not isinstance(item, dict) or not isinstance(item.get("found"), bool):
            raise ReadError(f"The reader's reply is missing '{key}'. Run it again.")
    for key, _ in HARD_QUESTIONS:
        item = hard.get(key)
        if not isinstance(item, dict) or not isinstance(item.get("answered"), bool):
            raise ReadError(f"The reader's reply is missing the '{key}' question. Run it again.")
    quotes = data.get("no_position", [])
    data["no_position"] = [q for q in quotes if isinstance(q, str) and q.strip()][:5] if isinstance(quotes, list) else []
    return data


def render(data: dict) -> str:
    out = ["WHAT A COLD READER COULD REPEAT BACK", ""]
    for key, label in REPEAT_BACK:
        item = data["repeat_back"][key]
        words = str(item.get("in_your_words", "")).strip()
        if item["found"]:
            out += [f"  FOUND      {label}", f"             {words}", ""]
        else:
            out += [f"  NOT FOUND  {label}", "             Rewrite this part: a cold reader could not say it back.", ""]
    out += ["THE FOUR QUESTIONS A SPONSOR ASKS", ""]
    for key, question in HARD_QUESTIONS:
        item = data["hard_questions"][key]
        says = str(item.get("what_the_pages_say", "")).strip()
        gap = str(item.get("still_open", "")).strip()
        out.append(f"  {'ANSWERED' if item['answered'] else 'OPEN    '}   {question}")
        if says:
            out.append(f"             Your pages say: {says}")
        if gap:
            out.append(f"             Still open: {gap}")
        out.append("")
    if data["no_position"]:
        out += ["SENTENCES THAT COMMIT NOBODY TO ANYTHING", ""]
        out += [f"  - {quote.strip()}" for quote in data["no_position"]]
        out.append("")
    out.append("This is practice, not a score. Your pair still reads the pages and attests the charter.")
    return "\n".join(out)


def load(path: Path) -> str:
    if not path.exists():
        raise ReadError(f"No file at {path}.")
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        raise ReadError(f"{path} is empty. Fill in the two pages first.")
    if len(text) > MAX_CHARS:
        raise ReadError(f"{path} is {len(text):,} characters. The two pages should be far shorter; the limit here is {MAX_CHARS:,}.")
    return text


def cold_read(cli, document: str, **kw) -> dict:
    raw = chat(cli, build_messages(document), max_tokens=2000,
               response_format={"type": "json_object"}, **kw)
    return parse(raw)


# ── self-test: no key, no network ────────────────────────────────────────────

class _Reply:
    def __init__(self, content: str):
        self.choices = [type("Choice", (), {"message": type("Message", (), {"content": content})()})()]


class _FakeClient:
    """Stands in for the proxy. Records what was sent; plays back canned replies or errors."""

    def __init__(self, script: list):
        self.script = list(script)
        self.sent: list[dict] = []
        self.chat = type("Chat", (), {"completions": self})()

    def create(self, **kw):
        self.sent.append(kw)
        step = self.script.pop(0)
        if isinstance(step, Exception):
            raise step
        return _Reply(step)


_GOOD = json.dumps({
    "repeat_back": {
        "ask": {"found": True, "in_your_words": "Money for eighteen months and one named leader."},
        "first_result": {"found": False, "in_your_words": ""},
        "how_it_stops": {"found": True, "in_your_words": "Usage is read on day 100 by the budget holder."},
    },
    "hard_questions": {
        "scope": {"answered": True, "what_the_pages_say": "Two functions, no third until day 100.", "still_open": ""},
        "vendor": {"answered": False, "what_the_pages_say": "", "still_open": "No exit is named."},
        "people": {"answered": True, "what_the_pages_say": "No AI-driven layoffs.", "still_open": ""},
        "measure": {"answered": True, "what_the_pages_say": "Completed visits per engineer.", "still_open": ""},
    },
    "no_position": ["We will explore further uses where appropriate.", "", 7],
})


def selftest() -> int:
    import tempfile

    failures: list[str] = []
    passed = 0

    def check(name: str, ok: bool, detail: str = "") -> None:
        nonlocal passed
        if ok:
            passed += 1
        else:
            failures.append(f"{name} {detail}".strip())

    def raises(name: str, fn, kind=ReadError) -> None:
        try:
            fn()
        except kind:
            check(name, True)
        except Exception as err:  # noqa: BLE001
            check(name, False, f"(raised {type(err).__name__})")
        else:
            check(name, False, f"(expected {kind.__name__})")

    # 1. What goes out: the alias, never a model name; JSON mode; the student's text.
    fake = _FakeClient([_GOOD])
    data = cold_read(fake, "THE ASK: fund two initiatives.")
    sent = fake.sent[0]
    check("one call is made", len(fake.sent) == 1)
    check("the model alias is sent", sent["model"] == MODEL == "mai", str(sent.get("model")))
    check("JSON mode is requested", sent["response_format"] == {"type": "json_object"})
    check("no temperature is sent", "temperature" not in sent)
    check("the document reaches the reader", "THE ASK: fund two initiatives." in sent["messages"][1]["content"])
    check("the reader is told to use only the text", "only what is written" in sent["messages"][0]["content"])
    for key, question in HARD_QUESTIONS:
        check(f"the '{key}' question is in the brief", question in sent["messages"][0]["content"])

    # 2. What comes back: parsed, cleaned, rendered.
    check("found flag kept", data["repeat_back"]["ask"]["found"] is True)
    check("empty and non-text quotes dropped", data["no_position"] == ["We will explore further uses where appropriate."])
    text = render(data)
    check("render marks a missing repeat-back", "NOT FOUND  The first measured result" in text)
    check("render marks an open question", "OPEN       Whose plan is this" in text)
    check("render shows what is still open", "Still open: No exit is named." in text)
    check("render says it is practice", "practice, not a score" in text)

    # 3. Replies that cannot be used fail with a message.
    raises("not JSON", lambda: parse("Sure! Here is my read."))
    raises("a list, not an object", lambda: parse("[]"))
    raises("a section missing", lambda: parse(json.dumps({"repeat_back": {}})))
    broken = json.loads(_GOOD)
    del broken["hard_questions"]["vendor"]
    raises("a question missing", lambda: parse(json.dumps(broken)))
    wrong = json.loads(_GOOD)
    wrong["repeat_back"]["ask"]["found"] = "yes"
    raises("a flag that is not true or false", lambda: parse(json.dumps(wrong)))

    # 4. The busy lane: wait once, then try again. Any other error is not swallowed.
    waits: list[int] = []
    notices: list[str] = []
    quiet = {"wait": waits.append, "notify": notices.append}  # no real sleep, no noise
    busy = _FakeClient([RuntimeError("Error code: 429 - burst limit"), _GOOD])
    cold_read(busy, "text", **quiet)
    check("a 429 is retried once", len(busy.sent) == 2 and waits == [25], f"{len(busy.sent)} calls, waits {waits}")
    check("the wait is announced", len(notices) == 1 and "waiting 25 seconds" in notices[0])
    twice = _FakeClient([RuntimeError("429"), RuntimeError("429")])
    raises("a second 429 is raised", lambda: cold_read(twice, "text", **quiet), RuntimeError)
    auth = _FakeClient([RuntimeError("Error code: 401 - bad key"), _GOOD])
    raises("a 401 is raised at once", lambda: cold_read(auth, "text", **quiet), RuntimeError)
    check("a 401 is not retried", len(auth.sent) == 1)

    # 5. Files.
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        raises("a file that is not there", lambda: load(t / "nope.md"))
        (t / "empty.md").write_text("  \n", encoding="utf-8")
        raises("an empty file", lambda: load(t / "empty.md"))
        (t / "huge.md").write_text("x" * (MAX_CHARS + 1), encoding="utf-8")
        raises("a file over the limit", lambda: load(t / "huge.md"))

    # 6. The worked example's two pages go through end to end.
    example = Path(__file__).resolve().parent.parent / "example" / "tarnwick-two-page-summary.md"
    doc = load(example)
    fake = _FakeClient([_GOOD])
    render(cold_read(fake, doc))
    check("the example summary is sent whole", doc in fake.sent[0]["messages"][1]["content"])

    for failure in failures:
        print(f"FAIL  {failure}")
    print(f"cold_read.py selftest: {passed} passed, {len(failures)} failed (no key used, no network)")
    return 1 if failures else 0


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    if len(argv) != 1 or argv[0].startswith("-"):
        print("Usage:\n  python tools/cold_read.py <your two-page summary>\n  python tools/cold_read.py --selftest")
        return 2
    try:
        document = load(Path(argv[0]))
        data = cold_read(client(), document)
    except ReadError as err:
        print(f"Fix this first: {err}")
        return 1
    except Exception as err:  # noqa: BLE001
        message = str(err)
        if "401" in message:
            print("The proxy refused the key (401). The mai_ key and OPENAI_BASE_URL travel together:\n"
                  "check both lines in .env. See FAQ.md.")
        else:
            print(f"The call did not go through: {message}")
        return 1
    print(render(data))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
