"""The scoring arithmetic from the Level 6a lessons, done for you.

Four small calculators. None of them needs a key, a network or any install:
plain Python 3, standard library only.

    python tools/score.py readiness   worksheets/readiness.csv
    python tools/score.py initiatives worksheets/initiatives.csv
    python tools/score.py vendors     worksheets/vendors.csv
    python tools/score.py scale 9000
    python tools/score.py --selftest

The weights and the lines (70%, 7.0, 4.0, 8.0, 6.0, 8-12x, 50-80x) are the
lessons'. The scores you type in are yours: a script cannot tell you whether
your culture is a 75. It only does the multiplication the same way every time,
so two people scoring the same portfolio get comparable numbers.

Every table it prints is Markdown, so you can paste it straight into an
artefact.
"""

from __future__ import annotations

import csv
import sys
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

# ── the lessons' numbers ─────────────────────────────────────────────────────
# Weights are whole percentages so the arithmetic is exact.

# Four readiness gates ("Why Pilots Fail", step V; "Charter Defence", step III).
# Each gate is scored 0-100. Below 70 overall: close the gaps before you begin.
READINESS = [
    ("culture", "Cultural foundation", 35),
    ("technical", "Technical infrastructure", 25),
    ("process", "Process maturity", 25),
    ("change", "Change capability", 15),
]
READINESS_LINE = Decimal(70)

# Five factors for one initiative ("Why Pilots Fail", step V). Each 0-10.
# Above 7.0 reads as sanity, below 4.0 as vanity.
INITIATIVE = [
    ("problem_and_economics", "Problem specificity and economic clarity", 30),
    ("technology_readiness", "Technology readiness", 25),
    ("workflow_integration", "Workflow integration", 20),
    ("vendor_maturity", "Competitive landscape and vendor maturity", 15),
    ("risk_and_governance", "Risk and governance readiness", 10),
]
SANITY_ABOVE = Decimal("7.0")
VANITY_BELOW = Decimal("4.0")

# Eight dimensions for one vendor ("Build vs Buy and Vendor Strategy", step III).
# Each 0-10. 8.0 and above: a strong candidate. Below 6.0: consider alternatives.
VENDOR = [
    ("feedback", "Feedback architecture", 20),
    ("cost", "True cost economics", 15),
    ("self_improvement", "Self-improvement", 15),
    ("multi_vendor", "Multi-vendor compatibility", 15),
    ("compliance", "Compliance and security", 15),
    ("industry", "Industry expertise", 10),
    ("validation", "Validation (the 30-day trial)", 5),
    ("future_proofing", "Future-proofing", 5),
]
VENDOR_STRONG_FROM = Decimal("8.0")
VENDOR_WEAK_BELOW = Decimal("6.0")

# Cost scaling, as multiples of what a 10-user pilot cost (same lesson, step III).
SCALE = [
    ("100-user deployment (months 3-5)", 8, 12),
    ("1,000-user enterprise (months 6-14)", 50, 80),
]


class SheetError(Exception):
    """Something in the worksheet a person has to fix. The message says where."""


# ── arithmetic ───────────────────────────────────────────────────────────────

def one_decimal(value: Decimal) -> Decimal:
    """Round half up to one decimal place, the way the lessons quote scores."""
    return value.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def weighted(scores: dict[str, Decimal], table: list[tuple[str, str, int]]) -> Decimal:
    """Sum of weight x score, with the weights as percentages. Rounded to one decimal."""
    total = sum((Decimal(weight) * scores[key] for key, _, weight in table), Decimal(0))
    return one_decimal(total / Decimal(100))


def initiative_band(score: Decimal) -> str:
    if score > SANITY_ABOVE:
        return "sanity (above 7.0)"
    if score < VANITY_BELOW:
        return "vanity (below 4.0)"
    return "in between (the lesson names no band here)"


def vendor_band(score: Decimal) -> str:
    if score >= VENDOR_STRONG_FROM:
        return "strong candidate (8.0 and above)"
    if score < VENDOR_WEAK_BELOW:
        return "consider alternatives (below 6.0)"
    return "in between (the lesson names no band here)"


def readiness_band(score: Decimal) -> str:
    if score < READINESS_LINE:
        return "below 70%: close the gaps before you begin"
    return "at or above the 70% line"


def money(value: Decimal) -> str:
    return f"{value.quantize(Decimal(1), rounding=ROUND_HALF_UP):,}"


# ── reading a worksheet ──────────────────────────────────────────────────────

def read_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise SheetError(f"No file at {path}. Copy one from worksheets/ and fill it in.")
    with path.open(newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        rows = []
        for raw in reader:
            row = {(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
            if any(row.values()):
                rows.append(row)
    if not rows:
        raise SheetError(f"{path} has a header but no rows. Fill in at least one.")
    return rows


def number(row: dict[str, str], column: str, low: int, high: int, where: str) -> Decimal:
    text = row.get(column, "")
    if text == "":
        raise SheetError(f"{where}: the '{column}' column is empty. It needs a number from {low} to {high}.")
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise SheetError(f"{where}: '{column}' is '{text}'. It needs a number from {low} to {high}.") from None
    if not value.is_finite() or value < low or value > high:
        raise SheetError(f"{where}: '{column}' is {text}. It needs a number from {low} to {high}.")
    return value


# ── the four calculators ─────────────────────────────────────────────────────

def score_readiness(path: Path) -> tuple[Decimal, list[str]]:
    rows = read_rows(path)
    by_gate = {row.get("gate", ""): row for row in rows}
    known = [key for key, _, _ in READINESS]
    unknown = [gate for gate in by_gate if gate not in known]
    if unknown:
        raise SheetError(f"{path}: the gate column has '{unknown[0]}'. Use exactly: {', '.join(known)}.")
    missing = [key for key in known if key not in by_gate]
    if missing:
        raise SheetError(f"{path}: no row for the '{missing[0]}' gate. All four gates need a score.")
    scores = {key: number(by_gate[key], "score", 0, 100, f"{path}, gate '{key}'") for key in known}
    total = one_decimal(sum((Decimal(w) * scores[k] for k, _, w in READINESS), Decimal(0)) / Decimal(100))
    lines = ["| Gate | Weight | Your score | Evidence |", "|---|---|---|---|"]
    for key, label, weight in READINESS:
        lines.append(f"| {label} | {weight}% | {scores[key]} | {by_gate[key].get('evidence', '')} |")
    lowest = min(scores.values())
    weakest = " and ".join(label.lower() for key, label, _ in READINESS if scores[key] == lowest)
    lines.append(f"| **Overall** | 100% | **{total}** | {readiness_band(total)}. Lowest score: {weakest}. |")
    return total, lines


def score_initiatives(path: Path) -> tuple[dict[str, Decimal], list[str]]:
    rows = read_rows(path)
    results: list[tuple[str, Decimal]] = []
    for i, row in enumerate(rows, start=2):
        name = row.get("initiative", "")
        if not name:
            raise SheetError(f"{path}, line {i}: the 'initiative' column is empty.")
        where = f"{path}, '{name}'"
        scores = {key: number(row, key, 0, 10, where) for key, _, _ in INITIATIVE}
        results.append((name, weighted(scores, INITIATIVE)))
    # Python's sort is stable, so equal scores keep the order you typed them in.
    results.sort(key=lambda r: r[1], reverse=True)
    lines = ["| Initiative | Score | Reads as |", "|---|---|---|"]
    lines += [f"| {name} | {score} | {initiative_band(score)} |" for name, score in results]
    return dict(results), lines


def score_vendors(path: Path) -> tuple[dict[str, Decimal], list[str]]:
    rows = read_rows(path)
    results: list[tuple[str, Decimal]] = []
    for i, row in enumerate(rows, start=2):
        name = row.get("vendor", "")
        if not name:
            raise SheetError(f"{path}, line {i}: the 'vendor' column is empty.")
        where = f"{path}, '{name}'"
        scores = {key: number(row, key, 0, 10, where) for key, _, _ in VENDOR}
        results.append((name, weighted(scores, VENDOR)))
    results.sort(key=lambda r: r[1], reverse=True)
    lines = ["| Vendor | Score | Reads as |", "|---|---|---|"]
    lines += [f"| {name} | {score} | {vendor_band(score)} |" for name, score in results]
    return dict(results), lines


def scale_cost(text: str) -> tuple[list[tuple[Decimal, Decimal]], list[str]]:
    try:
        pilot = Decimal(text.replace(",", ""))
    except InvalidOperation:
        raise SheetError(f"'{text}' is not a number. Give the cost of the 10-user pilot, for example: scale 9000") from None
    if not pilot.is_finite() or pilot <= 0:
        raise SheetError("The pilot cost has to be above zero.")
    ranges = [(pilot * low, pilot * high) for _, low, high in SCALE]
    lines = ["| Stage | Multiple of the pilot | Cost to plan for |", "|---|---|---|",
             f"| 10-user pilot (months 1-2) | 1x | {money(pilot)} |"]
    for (label, low, high), (lo, hi) in zip(SCALE, ranges):
        lines.append(f"| {label} | {low}-{high}x | {money(lo)} to {money(hi)} |")
    return ranges, lines


# ── self-test: no key, no network ────────────────────────────────────────────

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

    def raises(name: str, fn) -> None:
        try:
            fn()
        except SheetError:
            check(name, True)
        else:
            check(name, False, "(expected a SheetError)")

    D = Decimal
    # 1. The weights are the lessons' and each set adds up to the whole.
    check("readiness weights sum to 100", sum(w for _, _, w in READINESS) == 100)
    check("initiative weights sum to 100", sum(w for _, _, w in INITIATIVE) == 100)
    check("vendor weights sum to 100", sum(w for _, _, w in VENDOR) == 100)
    check("readiness weights", [w for _, _, w in READINESS] == [35, 25, 25, 15])
    check("initiative weights", [w for _, _, w in INITIATIVE] == [30, 25, 20, 15, 10])
    check("vendor weights", [w for _, _, w in VENDOR] == [20, 15, 15, 15, 15, 10, 5, 5])

    # 2. Hand-worked arithmetic.
    flat = {k: D(7) for k, _, _ in INITIATIVE}
    check("all sevens score 7.0", weighted(flat, INITIATIVE) == D("7.0"))
    hand = dict(zip([k for k, _, _ in INITIATIVE], map(D, [9, 6, 7, 6, 8])))
    check("9,6,7,6,8 scores 7.3", weighted(hand, INITIATIVE) == D("7.3"), str(weighted(hand, INITIATIVE)))
    half = dict(zip([k for k, _, _ in INITIATIVE], map(D, [8, 9, 8, 8, 9])))
    check("8.35 rounds half up to 8.4", weighted(half, INITIATIVE) == D("8.4"), str(weighted(half, INITIATIVE)))
    vhand = dict(zip([k for k, _, _ in VENDOR], map(D, [5, 4, 5, 3, 7, 7, 6, 5])))
    check("vendor 5,4,5,3,7,7,6,5 scores 5.1", weighted(vhand, VENDOR) == D("5.1"), str(weighted(vhand, VENDOR)))

    # 3. The lines sit where the lessons put them.
    check("7.0 is not yet sanity", initiative_band(D("7.0")).startswith("in between"))
    check("7.1 is sanity", initiative_band(D("7.1")).startswith("sanity"))
    check("4.0 is not vanity", initiative_band(D("4.0")).startswith("in between"))
    check("3.9 is vanity", initiative_band(D("3.9")).startswith("vanity"))
    check("vendor 8.0 is strong", vendor_band(D("8.0")).startswith("strong"))
    check("vendor 7.9 is in between", vendor_band(D("7.9")).startswith("in between"))
    check("vendor 6.0 is in between", vendor_band(D("6.0")).startswith("in between"))
    check("vendor 5.9 is weak", vendor_band(D("5.9")).startswith("consider"))
    check("readiness 69.9 is below the line", readiness_band(D("69.9")).startswith("below"))
    check("readiness 70 is at the line", readiness_band(D("70")).startswith("at or above"))

    # 4. Cost scaling.
    ranges, _ = scale_cost("9,000")
    check("9,000 pilot at 100 users", ranges[0] == (D(72000), D(108000)), str(ranges[0]))
    check("9,000 pilot at 1,000 users", ranges[1] == (D(450000), D(720000)), str(ranges[1]))
    raises("scale refuses words", lambda: scale_cost("lots"))
    raises("scale refuses zero", lambda: scale_cost("0"))

    # 5. Bad worksheets fail with a message, not a trace.
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / "r_missing.csv").write_text("gate,score,evidence\nculture,70,x\ntechnical,70,x\nprocess,70,x\n", encoding="utf-8")
        raises("readiness with a gate missing", lambda: score_readiness(t / "r_missing.csv"))
        (t / "r_range.csv").write_text("gate,score,evidence\nculture,170,x\ntechnical,70,x\nprocess,70,x\nchange,70,x\n", encoding="utf-8")
        raises("readiness score out of range", lambda: score_readiness(t / "r_range.csv"))
        (t / "r_name.csv").write_text("gate,score,evidence\nvibes,70,x\ntechnical,70,x\nprocess,70,x\nchange,70,x\n", encoding="utf-8")
        raises("readiness with an unknown gate", lambda: score_readiness(t / "r_name.csv"))
        header = "initiative," + ",".join(k for k, _, _ in INITIATIVE)
        (t / "i_blank.csv").write_text(f"{header}\nA,8,,8,8,8\n", encoding="utf-8")
        raises("initiative with a blank score", lambda: score_initiatives(t / "i_blank.csv"))
        (t / "i_word.csv").write_text(f"{header}\nA,8,high,8,8,8\n", encoding="utf-8")
        raises("initiative with a word for a score", lambda: score_initiatives(t / "i_word.csv"))
        (t / "i_empty.csv").write_text(f"{header}\n", encoding="utf-8")
        raises("initiative sheet with no rows", lambda: score_initiatives(t / "i_empty.csv"))
        raises("a file that is not there", lambda: score_vendors(t / "nope.csv"))
        (t / "i_order.csv").write_text(f"{header}\nLow,2,2,2,2,2\nHigh,9,9,9,9,9\n", encoding="utf-8")
        _, lines = score_initiatives(t / "i_order.csv")
        check("initiatives print highest score first", lines[2].startswith("| High |"), lines[2])

    # 6. The blank worksheets have the columns this script reads.
    root = Path(__file__).resolve().parent.parent
    for name, columns in (
        ("readiness.csv", ["gate", "score", "evidence"]),
        ("initiatives.csv", ["initiative"] + [k for k, _, _ in INITIATIVE]),
        ("vendors.csv", ["vendor"] + [k for k, _, _ in VENDOR]),
    ):
        with (root / "worksheets" / name).open(newline="", encoding="utf-8") as fh:
            head = next(csv.reader(fh))
        check(f"worksheets/{name} header", head == columns, str(head))

    # 7. The worked example: its worksheets give the numbers its charter quotes.
    ex = root / "example" / "worksheets"
    charter = (root / "example" / "tarnwick-charter.md").read_text(encoding="utf-8")
    total, r_lines = score_readiness(ex / "readiness.csv")
    check("example readiness is 73.0", total == D("73.0"), str(total))
    i_scores, i_lines = score_initiatives(ex / "initiatives.csv")
    check("example initiative scores", sorted(i_scores.values()) == [D("3.7"), D("4.5"), D("6.5"), D("7.3"), D("8.2")], str(i_scores))
    v_scores, v_lines = score_vendors(ex / "vendors.csv")
    check("example vendor scores", sorted(v_scores.values()) == [D("5.1"), D("6.8"), D("8.2")], str(v_scores))
    for line in r_lines[2:] + i_lines[2:] + v_lines[2:]:
        check("example charter carries the row", line in charter, f"-> {line}")

    for failure in failures:
        print(f"FAIL  {failure}")
    print(f"score.py selftest: {passed} passed, {len(failures)} failed")
    return 1 if failures else 0


# ── command line ─────────────────────────────────────────────────────────────

USAGE = """Usage:
  python tools/score.py readiness   worksheets/readiness.csv
  python tools/score.py initiatives worksheets/initiatives.csv
  python tools/score.py vendors     worksheets/vendors.csv
  python tools/score.py scale <cost of the 10-user pilot>
  python tools/score.py --selftest"""


def main(argv: list[str]) -> int:
    if argv == ["--selftest"]:
        return selftest()
    if len(argv) != 2 or argv[0] not in ("readiness", "initiatives", "vendors", "scale"):
        print(USAGE)
        return 2
    command, arg = argv
    try:
        if command == "readiness":
            _, lines = score_readiness(Path(arg))
        elif command == "initiatives":
            _, lines = score_initiatives(Path(arg))
        elif command == "vendors":
            _, lines = score_vendors(Path(arg))
        else:
            _, lines = scale_cost(arg)
    except SheetError as err:
        print(f"Fix this first: {err}")
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
