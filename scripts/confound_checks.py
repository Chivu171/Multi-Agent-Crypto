"""Confound checks for the main comparison and exposure of each strategy (no LLM calls).

    python -m scripts.confound_checks   # -> outputs/confound_checks/result.json

(a) Our system without the Mediator's time decay (gamma = 0): Financial and Sentiment read data
    of D-1 and lose a factor e^{-0.864}, Market reads D; undoing it gives all sources equal footing.
(b) CryptoTrade with fixed sizing: the sign of each of its actions mapped to +-0.5, our sizing.
    Approximate: its reflection prompt sees past daily returns, which would differ under this sizing.
Exposure: mean share of net worth held in BTC after each day's trade, next to return and accuracy.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import scripts.significance as sig  # noqa: E402
from baselines.cryptotrade.env import (  # noqa: E402
    DEV_WINDOWS, EX_RATE, GAS_FEE, STARTING_CASH_RATIO, STARTING_NET_WORTH, WINDOWS, load_prices,
)
from scripts.asset import RUNS, out_dir  # noqa: E402
from scripts.sell_rule import actions as sell_rule_actions  # noqa: E402
from scripts.trend_variants import actions_for, check_reproduction, load_window, simulate  # noqa: E402

OUT = out_dir("outputs/confound_checks")
NAMES = [*DEV_WINDOWS, *WINDOWS]
SETS = {"dev": list(DEV_WINDOWS), "test": list(WINDOWS), "pooled": NAMES}
UNDO_DECAY = math.exp(0.864)  # 1 / e^{-gamma * 86400 s}
NO_DECAY = {"flat": {"Financial_Agent": UNDO_DECAY, "Sentiment_Agent": UNDO_DECAY}}
MARKET_ONLY = {"flat": {"Financial_Agent": 0.0, "Sentiment_Agent": 0.0}}
TREND = {"ma": 50, "lookback": 30, "band": 0.05}  # trend filter selected on dev (trend_variants)


def agent_actions(name, run):
    steps = json.loads((RUNS / name / run / "steps.json").read_text())
    return [s["date"] for s in steps], [s["action"] for s in steps], np.prod([1 + s["today_roi"] for s in steps]) - 1


def btc_share(window, actions):
    """Mean share of net worth in BTC after each trade, with TradingEnv's arithmetic."""
    opens, rows = window["opens"], window["rows"]
    cash = STARTING_NET_WORTH * STARTING_CASH_RATIO
    coin = (STARTING_NET_WORTH - cash) / opens[rows[0]["i"]]
    shares = []
    for row, action in zip(rows, actions):
        price = opens[row["i"]]
        if action < 0 and coin > 0:
            coin_diff = -action * coin
            coin -= coin_diff
            cash += coin_diff * price - GAS_FEE * price - coin_diff * price * EX_RATE
        if action > 0 and cash > 0:
            cash_diff = action * cash
            cash -= cash_diff
            coin += cash_diff / price
            cash -= GAS_FEE * price + cash_diff * EX_RATE
        shares.append(coin * price / (cash + coin * price))
    return float(np.mean(shares))


def strategies(windows):
    out = {}
    for name, w in windows.items():
        check_reproduction([w])
        dates = [r["date"] for r in w["rows"]]
        acts = {"buy_and_hold": [1.0] + [0.0] * (len(dates) - 1)}  # CryptoTrade's rule: all cash into BTC on day 1
        for key, run in (("ct_full", sig.CT_FULL), ("ct_market_only", sig.CT_FULL.replace("full", "market_only"))):
            d, a, saved = agent_actions(name, run)
            assert d == dates, (name, key)
            assert abs(simulate(w, a)["total_return"] - saved) < 1e-6, (name, key)  # simulator matches the env
            acts[key] = a
        acts["ct_fixed_sizing"] = [0.5 * float(np.sign(a)) for a in acts["ct_full"]]
        acts["ours"] = actions_for(w)
        acts["ours_no_decay"] = actions_for(w, mult=NO_DECAY)
        acts["ours_market_only"] = actions_for(w, mult=MARKET_ONLY)
        acts["ours_trend_filter"] = actions_for(w, trend=TREND, use_filter=True)
        acts["ours_never_sell"] = sell_rule_actions(w, None, 0)
        out[name] = acts
    return out


def main():
    prices = load_prices()
    windows = {n: load_window(n, prices) for n in NAMES}
    acts = strategies(windows)
    sims = {n: {k: simulate(windows[n], a, daily=True) for k, a in acts[n].items()} for n in NAMES}
    res = {"summary": {}, "tests": {}, "windows": {n: {k: s["total_return"] for k, s in sims[n].items()} for n in NAMES}}
    for s, ns in SETS.items():
        res["summary"][s] = {}
        for k in acts[NAMES[0]]:
            r = [sims[n][k] for n in ns]
            calls = sum(x["directional_days"] for x in r)
            hits = sum(x["direction_accuracy"] * x["directional_days"] for x in r if x["directional_days"])
            res["summary"][s][k] = {"mean_return": float(np.mean([x["total_return"] for x in r])),
                                    "accuracy": hits / calls if k != "buy_and_hold" else None, "directional_days": calls,
                                    "btc_share": float(np.mean([btc_share(windows[n], acts[n][k]) for n in ns]))}
        pair = lambda a, b: sig.paired_bootstrap(  # noqa: E731
            [(np.array(sims[n][a]["daily_returns"]), np.array(sims[n][b]["daily_returns"])) for n in ns])
        res["tests"][s] = {"ours_no_decay - ours": pair("ours_no_decay", "ours"),
                           "ours_no_decay - ct_full": pair("ours_no_decay", "ct_full"),
                           "ct_fixed_sizing - ct_full": pair("ct_fixed_sizing", "ct_full"),
                           "ours - ct_fixed_sizing": pair("ours", "ct_fixed_sizing")}
    res["decisions_changed_without_decay"] = sum(a != b for n in NAMES for a, b in zip(acts[n]["ours"], acts[n]["ours_no_decay"]))
    res["decisions"] = sum(len(acts[n]["ours"]) for n in NAMES)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1))
    for s, rows in res["summary"].items():
        print(f"\n== {s}")
        for k, v in rows.items():
            acc = f"{v['accuracy'] * 100:5.1f}" if v.get("accuracy") is not None else "   --"
            print(f"{k:18s} return {v['mean_return'] * 100:6.2f}  acc {acc}  BTC share {v['btc_share']:.2f}")
        for k, t in res["tests"][s].items():
            print(f"  {k:26s} diff {t['diff'] * 100:+6.2f}  p {t['p']:.3f}")
    print("\ndecisions changed without decay:", res["decisions_changed_without_decay"], "of", res["decisions"])


if __name__ == "__main__":
    main()
