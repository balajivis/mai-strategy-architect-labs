"""The one piece of plumbing the kit needs: a client on the class proxy.

Same convention as the other Modern AI Pro kits. Your personal `mai_` key and
the class address travel together, both read from `.env`. You never name a
model: the proxy picks the class model, and the alias below is all a script
sends.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

MODEL = "mai"  # the proxy picks the class model; this value is ignored by design
CLASS_PROXY = "https://learn.modernaipro.com/api/llm/v1"


def client():
    """Load .env and return an OpenAI client on the class proxy. Fails with the fix, not a trace."""
    try:
        from dotenv import load_dotenv
        from openai import OpenAI
    except ImportError:
        print("The cold read needs two small packages. Run:  pip install -r requirements.txt")
        sys.exit(1)
    # Only the .env in the kit folder. Never one found further up the disk.
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    key = (os.environ.get("OPENAI_API_KEY", "") or os.environ.get("MAI_API_KEY", "")).strip()
    if not key or key.startswith("paste-your"):
        print(
            "No key found. Copy .env.example to .env and paste your personal mai_ key\n"
            "into OPENAI_API_KEY. The templates and tools/score.py need no key at all."
        )
        sys.exit(1)
    os.environ["OPENAI_API_KEY"] = key  # the SDK reads this one
    if not os.environ.get("OPENAI_BASE_URL", "").strip():
        os.environ["OPENAI_BASE_URL"] = CLASS_PROXY
    return OpenAI()


def chat(cli, messages: list[dict], *, wait=time.sleep, notify=print, **kw) -> str:
    """One chat call. Waits out a burst-limit 429 once: the class lane is shared."""
    for attempt in (1, 2):
        try:
            resp = cli.chat.completions.create(model=MODEL, messages=messages, **kw)
            break
        except Exception as err:  # noqa: BLE001
            if attempt == 1 and "429" in str(err):
                notify("(the shared class lane is busy; waiting 25 seconds, then trying once more)")
                wait(25)
                continue
            raise
    return (resp.choices[0].message.content or "").strip()
