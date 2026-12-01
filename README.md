# Explicit vs. implicit conflict handling in multi-agent LLM trading: code and results

Anonymous companion repository for the submission "Does Explicit Conflict Resolution Help Multi-Agent LLM Trading?
A Controlled Comparison with CryptoTrade". It contains our conflict-aware system, the reimplementation of
CryptoTrade's environment and agent, the saved outputs of every run reported in the paper, and the offline analyses
that turn them into the paper's numbers.

## Contents

| Path | What it is |
|---|---|
| `agents/`, `utils/` | Our system: three specialist agents, Conflict Analyzer, grounded debate with citation check, Mediator |
| `baselines/cryptotrade/` | CryptoTrade's environment, agent and rule baselines, reimplemented from the original code (commit `210da73`), with its BTC and ETH data (CC BY-NC-SA 4.0); `run.py` runs every system |
| `scripts/` | Offline analyses (no LLM calls) |
| `outputs/baselines/cryptotrade/` | `result.json` of every run; `runs_days.tar.xz` holds the per-day outputs (opinions, debates, decisions) |
| `outputs/<analysis>/` | Output of each offline analysis |
| `docs/eth_preregistration.md` | Pre-registration of the ETH check (Vietnamese original), with an English translation in `docs/eth_preregistration_en.md` |
| `tests/` | Unit tests (`pytest`) |
| `docs/PIPELINE.md` | Description of the original live pipeline (`main.py`), not used in the paper |

## Setup

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=unused   # the agent modules create an API client on import; the offline scripts make no calls
tar -xJf outputs/baselines/cryptotrade/runs_days.tar.xz -C outputs/baselines/cryptotrade
pytest -q
```

## Reproducing the paper's numbers without an LLM

Every number in the paper comes from the saved runs. Run the scripts from the repository root; each rewrites its own
folder under `outputs/`, and on the saved runs the output is byte-identical to the committed one.

| Paper | Command |
|---|---|
| Table 1 (returns), Table 6 (per-source ablations) | read from `outputs/baselines/cryptotrade/<window>/<run>/result.json` |
| Figure 2, confound checks (Section 5.2) | `python -m scripts.confound_checks` |
| Table 2 (accuracy), bootstrap tests (Sections 5.2, 5.6) | `python -m scripts.significance` |
| Longer horizons (Section 5.2) | `python -m scripts.horizon_analysis` |
| Timing permutation (Section 5.2) | `python -m scripts.timing_permutation` |
| Citation check statistics (Section 5.3) | `python -m scripts.verification_audit` |
| Debate audit of 30 dev days (Section 5.3) | `outputs/debate_audit/labels.json` |
| Improvements, Table 5 (Section 5.4, Appendix B) | `python scripts/trend_variants.py select`, then `evaluate` and `prespecified`; `python scripts/bias_correction.py select`, then `evaluate`; `python scripts/sell_rule.py select`, then `evaluate`; `python scripts/reliability_arbiter.py select`, then `evaluate`, `longrun`, `conflicts`; `python -m scripts.arbiter_sell_rule` |
| ETH check, Table 4 (Section 5.5) | `python scripts/eth_check.py` and `ASSET=eth python scripts/reliability_arbiter.py conflicts` |
| Second quantisation, standard labels (Table 7), prompt language (Section 5.6, Appendix E) | `result.json` of the `gemma-4-26b-a4b-it-qat` runs |

Each `select` step looks at the development windows only; `evaluate` applies the selection to the test windows once.

## Run names

| Name | Meaning |
|---|---|
| `bear`, `sideways`, `bull` | Test periods (CryptoTrade's BTC periods) |
| `dev_feb_apr`, `dev_aug_sep`, `dev_dec_jan` | Development periods Dev1, Dev2, Dev3 |
| `eth/<window>` | The same windows on ETH |
| `ours__<model>` | Our system (the "base" system in the paper; "eval-v1" in the pre-registration) |
| `ours_trend`, `ours_debias`, `ours_flip` | Longer trend context, debiasing prompts, debate may flip (Appendix B) |
| `ours_stdlabels`, `agent_paper_full_stdlabels` | Both systems with the two indicator labels in the textbook direction (Appendix E) |
| `ours_en` | Our system with English prompts (Section 5.6) |
| `agent_paper_full`, `agent_paper_market_only` | CryptoTrade full and market-only, prompts as in its paper |
| `google_gemma-4-26b-a4b-qat` | Main machine (all main results) |
| `gemma-4-26b-a4b-it-qat` | Second machine, GGUF Q4_0 (Section 5.6, Appendix E) |

## Rerunning the LLM systems

Both systems call one model served by LM Studio (temperature 0). The call cache of the original runs is not included,
so a rerun queries the model again; with a different quantisation or server, decisions can differ on some days
(Section 5.6 shows how much).

```bash
export LLM_BACKEND=lmstudio LMSTUDIO_MODEL=google/gemma-4-26b-a4b-qat BASE_URL=http://localhost:1234/v1 API_KEY=lm-studio
export CRYPTOTRADE_BASE_URL=$BASE_URL CRYPTOTRADE_MODEL=$LMSTUDIO_MODEL CRYPTOTRADE_API_KEY=lm-studio
python -m baselines.cryptotrade.run rules --window bull               # rule baselines, no LLM
python -m baselines.cryptotrade.run agent --window bull --variant full   # CryptoTrade
python -m baselines.cryptotrade.run ours --window bull                 # our system
```

Options: `--asset eth`, `--standard-labels`, `--prompt-lang en`, `--trend-context`, `--debias`, `--debate-flip`
(see `python -m baselines.cryptotrade.run -h`). Our agents' prompts are partly in Vietnamese by default; `--prompt-lang
en` uses an English translation of every instruction.

## Inverted indicator labels

`baselines/cryptotrade/verify_against_upstream.py` checks against a clone of the original CryptoTrade code that our
environment reproduces its rule results and its agent prompts over 12 steps, including the two inverted labels
(moving-average crossover and MACD) discussed in Section 4. `--standard-labels` gives both systems the textbook
direction.
