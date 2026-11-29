"""Statistics of the citation check on the saved runs (no LLM calls).

    python -m scripts.verification_audit   # -> outputs/verification_audit/result.json

For every RCA and debate update: how often the code check or the LLM review rejects it, and the
verdicts of the review. Citation precision: for fact claims that state precise numbers (with a decimal or
thousands separator), whether each number appears in the lines the claim cites, and whether it
appears anywhere in the evidence. Claims are in Vietnamese, so "5.445 BTC" or "26.038,41" may use
Vietnamese separators; both readings are tried. A number matches a quoted number if they are equal
after rounding the quoted one to the claim's decimals. The review judges a claim against the full
evidence, so a true claim with a wrong citation passes.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from baselines.cryptotrade.env import DEV_WINDOWS, WINDOWS  # noqa: E402
from scripts.asset import RUNS, out_dir  # noqa: E402
from scripts.trend_variants import RUN_NAME  # noqa: E402

OUT = out_dir("outputs/verification_audit")
CLAIM_NUMBER = re.compile(r"\d+(?:[.,]\d+)+")  # precise numbers only: 7.10, 26038.41, 31.000, 26.038,41
QUOTE_NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")  # English formatting in the evidence: 31,000.5


def readings(token):
    """(value, decimals) for each plausible reading of a number written in a Vietnamese claim."""
    out = set()
    if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", token):  # 26,253.78 (English thousands)
        out.add((float(token.replace(",", "")), len(token.split(".")[1]) if "." in token else 0))
    if re.fullmatch(r"\d+\.\d+", token):  # 7.10 (English decimal) or 5.445 (Vietnamese thousands)
        out.add((float(token), len(token.split(".")[1])))
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", token):
            out.add((float(token.replace(".", "")), 0))
    elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d+", token):  # 26.038,41
        whole, frac = token.split(",")
        out.add((float(whole.replace(".", "") + "." + frac), len(frac)))
    elif re.fullmatch(r"\d+,\d+", token):  # 7,10 (Vietnamese decimal) or 31,000
        out.add((float(token.replace(",", ".")), len(token.split(",")[1])))
        out.add((float(token.replace(",", "")), 0))
    elif not out:  # 1.234.567
        out.add((float(re.sub(r"[.,]", "", token)), 0))
    return out


def quoted_values(text):
    return {float(t.replace(",", "")) for t in QUOTE_NUMBER.findall(text) if t.replace(",", "").replace(".", "", 1).isdigit()}


def found(token, values):
    return any(round(v, d) == x or v == x for x, d in readings(token) for v in values)


def citation_precision(claims, evidence_values, tally):
    for claim in claims:
        tokens = CLAIM_NUMBER.findall(claim.get("text", ""))
        if claim.get("type") != "fact" or not tokens:
            continue
        cited = quoted_values(" ".join(c.get("quote", "") for c in claim.get("citations", [])))
        tally["claims"] += 1
        tally["in_cited_lines"] += all(found(t, cited) for t in tokens)
        tally["none_in_cited_lines"] += not any(found(t, cited) for t in tokens)
        tally["in_evidence"] += all(found(t, evidence_values) for t in tokens)


def audit(unit, record, stats, prec, evidence_values):
    attempts = record.get("attempts") or []
    stats[unit]["items"] += 1
    stats[unit][f"status:{record.get('status')}"] += 1
    stats[unit][f"attempts:{len(attempts)}"] += 1
    for a in attempts:
        if a.get("stage") != "review":
            stats[unit]["code_check_failures"] += 1
        for c in a.get("checks") or []:
            stats[unit][f"verdict:{c.get('verdict')}"] += 1
    if record.get("status") == "accepted" and attempts:
        claims = attempts[-1].get("claims") or []
        for c in claims:
            stats[unit][f"type:{c.get('type')}"] += 1
        citation_precision(claims, evidence_values, prec[unit])


def main():
    stats, prec, days = {u: Counter() for u in ("rca", "debate")}, {u: Counter() for u in ("rca", "debate")}, 0
    for name in [*DEV_WINDOWS, *WINDOWS]:
        for path in sorted((RUNS / name / RUN_NAME / "days").glob("*.json")):
            day = json.loads(path.read_text())
            v = day.get("validation") or {}
            outputs = v.get("debate_updated_outputs") or []
            if not v.get("trigger_debate_module") or not outputs:
                continue
            days += 1
            evidence_values = quoted_values(" ".join(e.get("content", "") for e in outputs[0].get("grounding_evidence", [])))
            audit("rca", v.get("rca_grounding") or {}, stats, prec, evidence_values)
            for o in outputs:
                for rnd in o.get("debate_audit") or []:
                    audit("debate", rnd, stats, prec, evidence_values)
    res = {"debate_days": days, "stats": {u: dict(sorted(c.items())) for u, c in stats.items()},
           "citation_precision": {u: dict(c) for u, c in prec.items()}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
