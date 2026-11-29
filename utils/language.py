"""Prompt language of our system.

The evaluated runs use Vietnamese instructions and Vietnamese output (PROMPT_LANG=vi, default).
PROMPT_LANG=en swaps every instruction the model sees for an English translation, to check
that the language does not drive the results. The evidence (prices, on-chain data, news) is
English in both cases. Read when a module is imported, so set it before importing the agents.
"""
import os

LANG = os.getenv("PROMPT_LANG", "vi")
if LANG not in ("vi", "en"):
    raise ValueError(f"PROMPT_LANG must be vi or en, got {LANG!r}")


def pick(vi, en):
    return en if LANG == "en" else vi
