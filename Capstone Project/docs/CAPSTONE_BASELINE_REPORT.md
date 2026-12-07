# FIN 43900 — Stage 1 independent baseline reproduction

## Project 1 — Walmart

The archived seven-command cold-run suite passed on **CPython 3.12.5**, with exit code 0 for each command. The run used the standard library and local Project 1 modules. A comparison with the archived cold-run log found identical substantive output after allowing for timestamp, interpreter executable spelling, and trailing whitespace. The original FCFF and legacy WACC sensitivity also exited 0 in separate runs.

| V3 scenario | Archived USD/share | Reproduced USD/share | Reproduced to cents | Result |
|---|---:|---:|---:|---|
| Downside | $32.40 | $32.3958 | $32.40 | Match |
| Base | $36.78 | $36.7804 | $36.78 | Match |
| Upside | $44.00 | $43.9999 | $44.00 | Match |

- All three scenarios passed statement and DCF controls. At the displayed precision, balance, cash-flow, debt, and finance-lease roll-forward gaps were zero. The downside reached the modeled $8,000.0M minimum cash floor and peaked at $2,125.5M in revolver use.
- The V3 base reproduced $334,855.577M enterprise value and $291,806.577M equity value. The independent bridge test returned $800M of equity and $8.00 per share in the synthetic known-answer case. The supplied V2 Walmart arithmetic returned $286,180.2M and $35.67 per share rounded.
- Both reverse-DCF solves reproduced the frozen $110.53 target to eight displayed decimals. The revenue-growth solve added 11.18448276 percentage points to the forecast path and the efficiency solve reduced the modeled cash operating expense ratio by 17.19207532 percentage points. The controls passed. These are model-implied scenarios using the frozen target price.
- The comparables validation and the **existing Project 1** V2 growth regression passed. That regression is one of the archived seven commands. The new capstone locked experiment was not run.
- The cold-run harness independently reported all 23 protected files in the disposable copy unchanged.

[Cold-run log](CAPSTONE_BASELINE_LOGS/project1-cold-run.log) · [Original FCFF log](CAPSTONE_BASELINE_LOGS/project1-legacy-fcff.log) · [Legacy WACC log](CAPSTONE_BASELINE_LOGS/project1-legacy-wacc.log)

## Recovered sources and dependency audit

All 16 Project 1 Python files parsed and all declared local imports resolved to files in the copy. In particular, the original `project1_fcff.py` imports the restored `walmart_proforma.py`. Its legacy path also ran successfully. The V3 module uses V2 for historical reconciliation. V2 uses `walmart_project1_proforma_v2.py` and has no dependency on the original model. All 23 files listed with before/after SHA-256 values in the archived cold-run log matched the current copies.

| Recovered file | Observed SHA-256 | Archive verification |
|---|---|---|
| `project1_fcff_v2.py` | `57db30adc4859211660c5fb1caed7d0b0f1a55a3892188e790a3394b4eab7541` | Exact match |
| `project1_fcff_v3.py` | `8c44a40f481b2facd713d0487371498f0241114cf416636e32215b6dfab20c12` | Exact match |
| `project1_fcff.py` | `8b5c4395bc9bfed37fb9400e73d21a8aed68bdaacc1b7b4353ff49bd1acffedf` | No archive hash located. Exact historical identity unverified. |
| `walmart_proforma.py` | `dcb29b3f7084113379f71b5e2387cf9a560d09a1fe8720c1a7eca551c6baeed6` | No archive hash located. Byte-identical to the present `walmart_project1_proforma.py`. Exact historical identity unverified. |

[Dependency and archival digest log](CAPSTONE_BASELINE_LOGS/preparation.log)

## Execution commands and environments

The preparation helper hashed both reference trees, used `tempfile.mkdtemp(prefix="fin439-baseline-")` and `shutil.copytree()` for the disposable copies, compared all original and copied hashes, and checked static imports and archived digests. Log redirections and exit statuses are preserved separately. Run directories below refer to the disposable copies.

```sh
# From the Capstone Project directory
python3.12 -B CAPSTONE_BASELINE_LOGS/prepare.py copy
logs="$PWD/CAPSTONE_BASELINE_LOGS"
work="$(cat "$logs/working-directory.txt")"

cd "$work/Project 1"
python3.12 --version
python3.12 -B walmart_project1_cold_run.py
python3.12 -B project1_fcff.py
python3.12 -B walmart_project1_wacc_scenarios.py
```

The cold-run harness invoked the following, in order, with `/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12 -B`: `walmart_project1_proforma_v3.py`, `project1_fcff_v3.py`, `walmart_project1_v3_final_scenarios.py`, `walmart_project1_reverse_dcf_v3.py`, `walmart_project1_comparables_v3.py`, `walmart_project1_equity_bridge_validation.py`, and `walmart_project1_revenue_growth_changed_input_test.py`.

```sh
cd "$work/Project 2"
python3.12 -m venv .venv
.venv/bin/python --version
.venv/bin/python -m pip --isolated --disable-pip-version-check install --no-cache-dir --retries 0 --timeout 12 -r requirements.txt
.venv/bin/python -m pip --isolated --disable-pip-version-check install --no-cache-dir --index-url https://pypi.org/simple --retries 0 --timeout 10 -r requirements.txt
CONDA_PKGS_DIRS="$work/conda-cache:/opt/anaconda3/pkgs" CONDA_ENVS_PATH="$work/conda-envs" CONDA_NO_PLUGINS=true /opt/anaconda3/bin/conda create --offline --yes --solver classic --prefix "$work/Project 2/.conda-baseline" python=3.12.4 streamlit=1.32.0 numpy=1.26.4 scipy=1.13.1
/opt/anaconda3/bin/python -m venv --system-site-packages .venv-offline
.venv-offline/bin/python --version
.venv-offline/bin/python -B -m pip --isolated --disable-pip-version-check install --no-index -r requirements.txt
.venv-offline/bin/python -B -m pip --isolated --disable-pip-version-check list --format=freeze
PYTHONPATH=src .venv-offline/bin/python -B -m unittest discover -s tests -p 'test*.py' -v
PYTHONPATH=src .venv-offline/bin/python -B scripts/generate_phase2_results.py
```

The server command was attempted through the shell and retried by the saved Python helper, which captures startup and probes loopback. The helper runs from the Capstone Project directory. The server runs from the Project 2 copy.

```sh
HOME="$work/streamlit-home" PYTHONPATH=src .venv-offline/bin/python -B -m streamlit run app.py --server.address 127.0.0.1 --server.port 8765 --server.headless true --server.fileWatcherType poll --browser.gatherUsageStats false
curl --noproxy '*' --connect-timeout 2 --max-time 3 --retry 8 --retry-connrefused --retry-delay 1 --fail --silent --show-error -i http://127.0.0.1:8765/_stcore/health
# From the Capstone Project directory
python3.12 -B CAPSTONE_BASELINE_LOGS/verify_streamlit.py
python3.12 -B CAPSTONE_BASELINE_LOGS/compare.py
python3.12 -B CAPSTONE_BASELINE_LOGS/prepare.py verify
```

## Project 2 — Meridian

The full suite passed, **60 of 60 tests in 52.102 seconds**, including the Streamlit AppTest that executes the dashboard and exercises its controls. This matches the archived 60 passing tests. Altair emitted `jsonschema.RefResolver` deprecation warnings. The frozen report generator exited 0 and reproduced the baseline and committee disposition below.

| Baseline measure | Archived | Reproduced |
|---|---:|---:|
| BIL / IEF / LQD / VT weights | 48% / 0% / 0% / 52% | 48% / 0% / 0% / 52% |
| Gross annual expected return | 7.5017% | 7.5017% |
| Net annual expected return after illustrative transition cost | 7.4517% | 7.4517% |
| Annualized volatility | 7.8242% | 7.8242% |
| Modeled after-cost hurdle | 7.3965% | 7.3965% |
| Market inputs | 59 monthly returns through 2026-09-30 | 59 monthly returns through 2026-09-30 |
| Decision | HOLD funded deployment | HOLD funded deployment |

The unrounded portfolio measures match the archived JSON exactly. All four generated reports differed at the byte level. Their complete line diffs show only analysis and evaluation date changes from 2026-11-18 to 2026-12-06 UTC. Frozen market inputs were not refreshed.

**Environment limitation:** The clean CPython 3.12.5 virtual environment was created successfully. Both pip index attempts reported no available distribution for the pinned Streamlit package in this runtime. The offline Conda resolver also reported the requested packages unavailable from its cached channel metadata. The successful runs used a separate virtual environment with `--system-site-packages` on Anaconda CPython 3.12.4. The offline pip check confirmed the existing pinned packages, Streamlit 1.32.0, NumPy 1.26.4, and SciPy 1.13.1. Key transitive versions were Altair 5.0.1, pandas 2.2.2, PyArrow 14.0.2, jsonschema 4.19.2, and Tornado 6.4.1, with pip 24.0. This establishes reproduction with the available local stack. Installing the requirements from scratch into a fully isolated environment remains unverified.

**Live-server limitation:** The loopback launch reached Tornado's socket bind and failed with `PermissionError: [Errno 1] Operation not permitted`. The health endpoint was unavailable. The managed runtime did not permit the local server launch. The passed in-process AppTest verifies dashboard execution and controls.

[Full test log](CAPSTONE_BASELINE_LOGS/project2-tests.log) · [Generator log](CAPSTONE_BASELINE_LOGS/project2-generate.log) · [Archived-versus-actual comparison](CAPSTONE_BASELINE_LOGS/comparison.log) · [Executed portfolio JSON](CAPSTONE_BASELINE_LOGS/reproduced-phase2_results.json) · [Executed decision report](CAPSTONE_BASELINE_LOGS/reproduced-phase4a_decision_support.md) · [Package versions](CAPSTONE_BASELINE_LOGS/project2-package-versions.log) · [Clean install log](CAPSTONE_BASELINE_LOGS/project2-install.log) · [Live launch log](CAPSTONE_BASELINE_LOGS/project2-streamlit-retry.log)

## Reference integrity and next steps

All **148 files** across the two reference projects matched their pre-run SHA-256 digests. There were zero changed, added, or missing files. The disposable copies matched the original manifests before execution. The copy paths are recorded in `CAPSTONE_BASELINE_LOGS/working-directory.txt`. Archived source, data, and output files were preserved. No assumptions were changed. Integration and the new capstone locked experiment did not begin.

[Before hashes](CAPSTONE_BASELINE_LOGS/reference-before.json) · [Copy hashes](CAPSTONE_BASELINE_LOGS/disposable-before.json) · [After hashes](CAPSTONE_BASELINE_LOGS/reference-after.json) · [Integrity check](CAPSTONE_BASELINE_LOGS/integrity.log)

1. Close the remaining Stage 1 environment checks on a machine that can install the pinned packages and bind loopback. Capture the clean-install versions, run the suite and generator, then start Streamlit and verify the HTTP health check and browser session.
2. Carry forward the reproduced outputs as the baselines. For Meridian, compare substantive report content with run-date metadata handled separately. For Walmart, preserve the archive's provisional valuation labels and keep any assumption changes in a separate future stage.
3. Resolve the shared decision-date and VT holdings evidence before integration. The reproduced Meridian HOLD is a historical model disposition, and the Walmart pass confirms arithmetic and reproducibility under the stored assumptions. The runs did not independently validate financial-source dates, mandate evidence, or the proposed look-through exposure.
