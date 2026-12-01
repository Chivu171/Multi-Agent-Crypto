# Pre-registration: ETH 2023 check (English translation)

Translation, made for review, of `eth_preregistration.md`, which is the original in Vietnamese. If the two differ,
the original applies. In the paper, "eval-v1" below is called the base system.

Written on 18/10/2026, **before the ETH data was downloaded** into the repository and before any system was run on
ETH. Every configuration below is fixed from the BTC experiments; no parameter is tuned on ETH. All results will be
reported, including if the hypothesis fails.

## Data

CryptoTrade's ETH dataset (original repository Xtra-Computing/CryptoTrade, branch `master`, licence CC BY-NC-SA 4.0):
`eth_daily.csv` (prices), `eth_more_transaction_statistics.csv` (on-chain), `gnews/` (news). Read exactly as in
`get_paths('eth')` of the original `eth_env.py`.

Six windows, the same dates as for BTC:

| Window | Dates |
|---|---|
| dev_feb_apr | 2023-02-20 → 2023-04-11 |
| bear (test) | 2023-04-12 → 2023-06-16 |
| sideways (test) | 2023-06-17 → 2023-08-25 |
| dev_aug_sep | 2023-08-26 → 2023-09-30 |
| bull (test) | 2023-10-01 → 2023-12-01 |
| dev_dec_jan | 2023-12-02 → 2024-01-31 |

There is no parameter selection on ETH, so all six windows are used as validation data; the dev/test names are only
for comparison with BTC.

## Systems

- **Proposed system**: exactly the eval-v1 code (conflict threshold 0.4, 2-round debate without direction changes,
  Mediator, ±0.5 mapping), model `google/gemma-4-26b-a4b-qat`. Only the asset name in the text changes (BTC → ETH,
  Bitcoin → Ethereum). **CryptoTrade's indicator labels are kept unchanged** (including the inverted labels), so
  that the system that was analysed is the one being checked.
- **CryptoTrade full**: `paper` configuration, asset name ETH, same model.
- **Rule strategies**: Buy & Hold, SMA, SLMA, MACD, Bollinger, compared with Table 2 of the original paper where
  available.

## Main hypothesis (H1)

Reliability arbiter, **fixed configuration**:
- conflict day = at least one positive and one negative Mediator contribution;
- vote by Σ dᵢ·(rᵢ − 0.5), rᵢ = (number of correct calls + 5) / (number of directional calls + 10) on **earlier**
  conflict days, accumulated over all six windows in chronological order; the outcome of a day is known at the next
  day's open;
- days without conflict keep the eval-v1 decision; mapped to ±0.5.

**H1**: on ETH, pooled over the six windows, the arbiter's directional accuracy over all trading days is higher than
eval-v1's.

Test: difference in accuracy (arbiter − eval-v1), 95% confidence interval from a 5-day block bootstrap over days
(10,000 resamples, seed 0). H1 is supported if the lower bound of the interval is above 0. Returns are reported as
well (expected not to rise, since on BTC the arbiter lowered returns).

## Secondary results (descriptive, no parameter selection)

1. Return of the proposed system against CryptoTrade full and Buy & Hold (dev, test, pooled), bootstrap as on BTC.
2. Directional accuracy of each agent at 1, 3 and 7 days against chance with the same BUY share.
3. BUY share of CryptoTrade full.
4. The "never SELL" rule (selected on BTC dev) against CryptoTrade.
5. The order-shuffling permutation.
6. Share of days on which the Market agent says SELL when the price is above both EMA20 and EMA50.
7. The table of resolutions on conflict days (table tab:conflict-rules of the report).
