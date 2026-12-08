# Stage 8A | Clean application verification and recording plan

**Verified in isolation.** A new CPython 3.12.5 venv installed all five pinned dependencies from cached wheels, with system site packages disabled. `pip check` reported no broken requirements. With a clean process environment, the revised Streamlit app rendered its title and all three review tabs in AppTest without a script exception. The default financial export matched the frozen baseline byte-for-byte. The full dashboard test passed after pre-importing PyArrow on the main thread, and the targeted cross-component failure test passed.

**Verified in Chrome on December 7, 2026.** The student reported a fresh dependency installation in ordinary macOS Terminal, with `pip check` reporting no broken requirements. The revised Streamlit app launched at `http://127.0.0.1:8503`. The student observed the **Committee decision** dashboard, **Valuation basis** and **Portfolio stress comparison** rendering correctly and downloaded the integrated review JSON. ChatGPT independently ran `shasum -a 256` and `cmp` on the local browser download and frozen baseline. The files matched byte-for-byte and both hashed to `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. [Download comparison evidence](docs/evidence/stage8a/browser-download-verification.log)

The verified browser scope covers those three displays and the JSON download. Selector interactions, other browser controls, a separate HTTP health request and live Purdue use were not confirmed in this session. The automated dashboard test is separate. The app and browser verification are in review commit `1380c0b`. Final grader access still needs checking. [Stage 6B](CAPSTONE_STAGE6B_REPORT.md) · [Stage 7](CAPSTONE_STAGE7_REPORT.md) · [Transfer workflow](docs/STAGE8A_REVIEW_TRANSFER.md)

The transfer was rehearsed in a disposable clone of the review checkout. The Stage 8A rehearsal staged exactly 20 allowlisted files under the nested Capstone folder, passed staged credential-pattern and configured-key checks, and matched the published lock, Stage 5B record and frozen artifacts. The actual review checkout was left clean. The review branch now contains the earlier transfer as `1380c0b`. The linked workflow covers the Stage 8B follow-up. [Transfer instructions](docs/STAGE8A_REVIEW_TRANSFER.md)

## Stage 9B fresh-checkout verification

On December 8, 2026, the student reported the following results from a new GitHub clone pinned to `185a656e537696254c1653d6d392b1dca717dad0`.

| Evidence type | Student-reported result |
|---|---|
| Terminal setup | Pinned checkout succeeded. Dependencies installed in a new Python virtual environment, and `pip check` reported no broken requirements. |
| Automated output comparison | The generated financial JSON matched the frozen baseline byte-for-byte. The reported SHA-256 matched the original baseline, whose recorded digest is `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. |
| Automated failure test | `test_post_cutoff_or_unknown_holdings_availability_blocks_review` passed from the fresh checkout. It checks that inadmissible holdings block the combined result and retain the broad-only diagnostic. |
| Chrome observations | Streamlit launched and all three tabs rendered. The student checked scenario filtering and confirmed that the browser JSON download reproduced the frozen results. |
| GitHub access observation | The student completed an incognito access check. Final grader permissions and the accessibility of the eventual submission package are separate checks. |

These results were supplied by the student. The December 7 isolated app tests and independently checked browser download above remain separate execution evidence. [Stage 9 transfer workflow](docs/STAGE9_REVIEW_TRANSFER.md)

## Clean installation and browser launch

Run this in ordinary macOS Terminal using Python 3.12. The venv and Streamlit profile are in a fresh temporary directory. The process receives an explicit environment that omits the Purdue variables and does not source `.env`. Each command after venv creation uses the new interpreter. If a command fails, stop and record its error before continuing.

```zsh
set -e
capstone_verify_dir="$(mktemp -d /tmp/fin439-recording.XXXXXX)"
git clone --branch capstone-import-review https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research.git "$capstone_verify_dir/repo"
git -C "$capstone_verify_dir/repo" checkout --detach 185a656e537696254c1653d6d392b1dca717dad0
git -C "$capstone_verify_dir/repo" rev-parse HEAD
cd "$capstone_verify_dir/repo/Capstone Project"
python3.12 --version
python3.12 -m venv "$capstone_verify_dir/venv"
capstone_python="$capstone_verify_dir/venv/bin/python"
mkdir "$capstone_verify_dir/profile" "$capstone_verify_dir/downloads"
printf 'Verification directory: %s\n' "$capstone_verify_dir"

"$capstone_python" -m pip --isolated --disable-pip-version-check install --no-cache-dir --index-url https://pypi.org/simple -r requirements.txt
"$capstone_python" -m pip check
"$capstone_python" -m pip list --format=freeze
"$capstone_python" -c 'import sys, streamlit, numpy, scipy, requests, pyarrow; assert sys.prefix != sys.base_prefix; print(sys.executable); print(streamlit.__version__, numpy.__version__, scipy.__version__, requests.__version__, pyarrow.__version__)'

env -i HOME="$capstone_verify_dir/profile" PATH=/usr/bin:/bin PYTHONPATH="$PWD/src" \
  "$capstone_python" -B -m scripts.generate_integrated_review --output "$capstone_verify_dir/baseline.json"
cmp "$capstone_verify_dir/baseline.json" outputs/integrated_review.json
shasum -a 256 "$capstone_verify_dir/baseline.json" outputs/integrated_review.json
env -i HOME="$capstone_verify_dir/profile" PATH=/usr/bin:/bin PYTHONPATH="$PWD/src" \
  "$capstone_python" -B -m unittest discover -s tests -p test_integrated_review.py -k post_cutoff -v

env -i HOME="$capstone_verify_dir/profile" PATH=/usr/bin:/bin PYTHONPATH="$PWD/src" \
  "$capstone_python" -B -m streamlit run app.py \
  --server.address 127.0.0.1 --server.port 8501 --server.headless true \
  --server.fileWatcherType poll --browser.gatherUsageStats false
```

These commands reproduce the pinned recording preflight completed by the student on December 8. The earlier December 7 Chrome check used the revised workspace. The expected version line is `1.32.0 1.26.4 1.13.1 2.34.2 20.0.0` in the order above. `requirements.txt` pins the direct dependencies. The resolved transitive packages can differ from the cached comparison environment. The successful browser session used port 8503. Use that port consistently in both commands and the browser URL if you want to reproduce that address.

In a second Terminal window, check the server and open the browser:

```zsh
curl --noproxy '*' -fsS http://127.0.0.1:8501/_stcore/health
open http://127.0.0.1:8501
```

1. Confirm the endpoint returns `ok`. In the browser, wait for the title **Walmart Valuation and Meridian Portfolio Risk** and the **Committee decision** section. Confirm **HOLD funded deployment**, **REVISE before decision-use approval**, **REVIEW_REQUIRED**, **48% BIL / 52% VT** with IEF and LQD at zero, **$13,019,603** combined loss and **$19,603** incremental Walmart loss.
2. In **Integrated stress**, open **Valuation basis** and **Verified historical holdings evidence**. Scroll to **Portfolio stress comparison** and open **Allocations, look-through exposure and isolated Walmart loss**. Confirm the tables render at the recording viewport.
3. In **Meridian portfolio and mandate**, inspect **Portfolio comparison**, **Rule-by-rule mandate assessment** and **Stress-test scenario analysis**. Try the portfolio and scenario selectors and restore the defaults. In **AI evidence review**, confirm the fresh session says it awaits a validated review. An archived blocked outcome is shown in the saved record. Keep the review button untouched for this credential-free verification.
4. Use **Download integrated review JSON** in **Integrated stress**. Save the browser download as `integrated_review.json` inside the `downloads` folder under the printed verification directory. After stopping the server with Control-C, run the following in the original Terminal:

```zsh
cmp "$capstone_verify_dir/downloads/integrated_review.json" outputs/integrated_review.json &&
shasum -a 256 "$capstone_verify_dir/downloads/integrated_review.json" outputs/integrated_review.json
```

Both hashes should be `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. Record the browser, date, dependency versions, whether the three tabs and download worked, and the first failure and resolution if one occurred. Keep the temporary environment for rehearsal. After the final revised tree is published, repeat from a fresh clone under its nested `Capstone Project/` directory and record the final revision with `git rev-parse HEAD`.

### Executed verification

| Check | Actual result |
|---|---|
| Online clean install | Both pip attempts found no distribution for the first pinned package in this environment. A direct curl probe separately reported it could not resolve `pypi.org`. |
| Isolated install recovery | Installed all five pins with `pip --isolated install --no-index --find-links <temporary-wheel-directory> -r requirements.txt`, using wheel archives recovered from the local pip download cache. No installed development packages were inherited. `pip check` passed. Notable resolved transitive versions were Altair 5.5.0, pandas 2.3.3 and Tornado 6.6.2. |
| Credential-free AppTest | The first full dashboard test timed out at its 20-second first-render limit. A diagnostic retry showed cold PyArrow loading and rendered the title and tabs without script exceptions using a 65-second first-render limit. A separate run pre-imported PyArrow and passed the existing full dashboard AppTest, including its control and download assertions (1/1 in 31.099 seconds). |
| Targeted integration failure test | `test_post_cutoff_or_unknown_holdings_availability_blocks_review` passed in the isolated venv with a clean process environment. |
| Default export | `python -B -m scripts.generate_integrated_review --output <temporary-directory>/baseline.json` with `PYTHONPATH=src` generated bytes identical to the frozen baseline. No scenario inputs were changed. |
| Managed sandbox Streamlit server | Loopback TCP and Unix socket binds failed with `PermissionError: [Errno 1] Operation not permitted`. The separate ordinary-Terminal browser session below succeeded. |
| Student-observed browser execution | Fresh install with no broken requirements. Chrome loaded port 8503 on December 7, 2026. The three named views rendered and the browser JSON download completed. |
| Independent browser download check | `cmp` returned 0 and both SHA-256 hashes matched the frozen baseline. [Check log](docs/evidence/stage8a/browser-download-verification.log) |

The full dashboard test recovery can be reproduced in the clean venv after installation:

```zsh
env -i HOME="$capstone_verify_dir/profile" PATH=/usr/bin:/bin PYTHONPATH="$PWD/src" \
  "$capstone_python" -B -c 'import pyarrow; import unittest; unittest.main(module=None)' \
  discover -s tests -p test_app.py -v
```

## Recording setup and disclosures

Keep your face on camera and the evidence readable. Use separate descriptive YouTube titles and choose Unlisted or Public. Enable transcripts. Use the timings below as rehearsal targets and enter the actual durations and evidence timestamps in the manifest after recording. Produce and correct the three plain-text transcripts from the recordings. The outlines are preparation notes. [Official Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Student checklist](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md) · [Submission architecture](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/PROJECT-SUBMISSION-ARCHITECTURE.md)

Open **each video** with these disclosures in your own words:

> I used OpenAI Codex and ChatGPT for implementation support, testing, documentation and recording preparation. Purdue GenAI Studio supplied evidence-review findings, and ChatGPT assisted with drafting analyst dispositions and the locked prediction. I take responsibility for my analysis and decisions. This is an educational project and does not constitute investment advice.

For Video 3, the first frame shows the live application while you deliver the disclosure. If you discuss the locked prediction, say that ChatGPT assisted and that you reported an instructor waiver of the AI-off requirement. The project records do not independently confirm the waiver. If you discuss the saved dispositions, distinguish those assisted entries from the source check you personally perform before recording.

### Repository and recording bookmarks

Use the [pinned review revision `185a656`](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/tree/185a656e537696254c1653d6d392b1dca717dad0/Capstone%20Project) for rehearsal. It includes the revised application, browser evidence and Stage 8B source check. When recording, identify the exact revision used and make any later documentation updates distinguishable.

- [`b186b6c` nested import](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/tree/b186b6cf55c6f5f0436375075a171676349dadee/Capstone%20Project) preserved the earlier implementation history. [`643620e` integration](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/commit/643620e90bc350fdf31312551a9c963b00bd55fa) documents the corporate-to-portfolio link. Earlier implementation commits can display paths at repository root.
- [`4edd9b3` Purdue component](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/commit/4edd9b37eae360e6dcaa1c022ac718e80c8e6a3c) and [`4a1c794` actual review record and PyArrow pin](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/commit/4a1c7943ed2f6ea8300eac421ec50877f882e4b0) support Videos 1 and 2.
- [`32d6771` published pre-run prediction](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/32d677179edb84bc1be93c8e240bff57d75784b0/Capstone%20Project/docs/validation-and-ai-use.md#pre-run-prediction) and [`8e7ec54` published post-run results](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/8e7ec54897ffeb27d3c7480f53ec29d55ea2cccf/Capstone%20Project/docs/validation-and-ai-use.md#post-run-results) support Video 2 and an optional brief reference in Video 3.

## Video 1 | How the system was built and one AI claim checked

**Maximum 6:00. Target 5:35.**

| Rehearsal time | Show | Explain |
|---|---|---|
| 0:00–0:25 | Webcam and application title | Opening disclosures, followed by the Meridian committee's two decisions. |
| 0:25–1:20 | Reuse register, integration commit `643620e`, **Integrated stress** | What came from Walmart V3 and Meridian, one consequential design change you can explain from your own work, and why issuer-risk attribution is a better fit than having a single-stock valuation choose ETF weights. [Reuse register](docs/REUSE_REGISTER.md) |
| 1:20–2:05 | **AI evidence review**, **Manual fallback and exact prompt**, Purdue implementation commit `4edd9b3` | Purdue reviews evidence gaps. The validator checks structure and packet references. Two API responses failed validation. The actual accepted record used the manual route with `gpt-oss:120b`. Identify `request_purdue_review()` and `record_manual_review()`. [Stage 5A report](CAPSTONE_STAGE5A_REPORT.md) |
| 2:05–4:30 | Accepted Purdue record, Finding 3, SEC schedule and filing index, mandate source, your calculation and dated source notes | Show the original claim, source values and units, filing dates, your recalculation and what you can conclude. Then state your own disposition and what remains open. |
| 4:30–5:35 | Saved disposition and readiness fields, review tab, memo | The archive shows eight reviewed findings, three corrections, zero unreviewed and seven material open. It records `BLOCKED_MATERIAL_FINDINGS`. Explain how the analyst gate affects readiness while the valuations, allocation and recommendations come from the deterministic engine. |

### Completed source verification for Video 1

Use [my December 7 source verification](docs/finding-3-source-verification.md) alongside the original [Purdue Finding 3](docs/evidence/stage5a/live-2026-12-07/purdue-manual-validated.json). Show the Walmart line and net assets in the SEC schedule, the observation and filing dates in the index, and the 8% issuer limit in Lab 13. Recreate the two calculator steps, then explain why the common-stock exposure of 0.219255% supports a narrow conclusion. Point out the futures and forward currency disclosures and explain the open question about indirect exposure and applying Meridian's rules inside the ETF. State your `corrected_open` disposition and disclose ChatGPT's guidance and drafting assistance. Keep the original saved disposition and the later personal check visible as separate records.

## Video 2 | Technical walkthrough and failure demonstration

**Maximum 10:00. Target 9:30.**

| Rehearsal time | Show | Explain |
|---|---|---|
| 0:00–0:25 | Webcam, nested repo and revision | Opening disclosures and the October 5 retrospective case and the pinned clean-checkout evidence. |
| 0:25–1:45 | **Committee decision**, README, environment steps, requirements file and frozen JSON | How a clean reviewer starts the system, what is pinned, and how to reproduce the visible baseline. Show the result of the byte comparison. [README](README.md) · [Frozen baseline](outputs/integrated_review.json) |
| 1:45–3:15 | **Valuation basis**, historical holdings expander, corporate source | Trace `project1_fcff_v3.py` and `walmart_project1_v3_final_scenarios.py` through `scenario_input.py:build_scenario_input()` and `evidence.py:validate_holding()`. Show `config/corporate_finance.json` and `data/holdings/vt_wmt_2026-07-31.json`. Distinguish historical 7.00% from proposed 8.1675% WACC. |
| 3:15–4:40 | **Portfolio stress comparison**, Meridian portfolio tab and source | Trace `phase2.py:run_phase2()` and `optimizer.py:minimum_volatility_grid()` into `integrated.py:run_integrated_application()` and `build_integrated_review()`. Explain pro-rata VT exposure and `VT weight × (1 + broad shock) × Walmart weight in VT × issuer shock`. Show `config/integrated_risk.json` and `export_review()` connecting the app download and CLI export. |
| 4:40–6:10 | `tests/test_integrated_review.py` and a Terminal test run | Read the exact missing/post-cutoff test and show it passing. The broad-only result survives while the combined result is withheld and integrated review is blocked. Connect the failure to an investment decision that would otherwise rely on inadmissible evidence. |
| 6:10–7:15 | **AI evidence review**, `evidence_review.py`, `evidence_review_ui.py`, saved Purdue JSON | Show `validate_review_response()`, `request_purdue_review()`, `record_manual_review()` and `evidence_readiness()`. Separate mocked software tests, the saved genuine manual response and the deterministic results. |
| 7:15–9:30 | Published `32d6771` versus `8e7ec54`, input diff, log and changed JSON | Show the recorded order, exact `−0.25 → −0.35` input change and successful exit using the archived run. Compare combined loss **$13.020M → $18.217M** and incremental Walmart loss **$19,603 → $16,989**. Explain the smaller post-shock Walmart exposure and unchanged decisions. Disclose ChatGPT assistance and the reported waiver. End with one unresolved evidence limitation. [Locked report](CAPSTONE_STAGE5B_REPORT.md) · [Validation index](docs/VALIDATION_INDEX.md) |

For the live software test, use the new venv from the launch steps in the project directory. It only runs the cross-component test:

```zsh
env -i HOME="$capstone_verify_dir/profile" PATH=/usr/bin:/bin PYTHONPATH="$PWD/src" \
  "$capstone_python" -B -m unittest discover -s tests -p test_integrated_review.py -k post_cutoff -v
```

The test method is `IntegratedReviewTests.test_post_cutoff_or_unknown_holdings_availability_blocks_review`. Bookmark the [test source](tests/test_integrated_review.py), [exact changed input](docs/evidence/stage5b/changed-input.diff), [run log](docs/evidence/stage5b/run.log), [exit status](docs/evidence/stage5b/run.exit) and [changed output](docs/evidence/stage5b/changed-review.json). Use the archived files to demonstrate Stage 5B.

## Video 3 | Committee recommendation with live app opening

**Maximum 8:00. Target 7:30.**

| Rehearsal time | Show | Explain |
|---|---|---|
| 0:00–0:45 | Live app on the **Committee decision** section, webcam visible | Opening disclosures, then **HOLD funded deployment** and **REVISE before decision-use approval**. Identify the committee, the $100 million case, seven-year horizon with annual rebalancing, rolling five-year after-cost objective, October 5 cutoff and paper-only ask. |
| 0:45–2:10 | Headline metrics, **Portfolio stress comparison** and look-through expander | Model allocation **48% BIL / 52% VT**, **−13.0196%** combined stress, **$19,603** incremental issuer loss and **REVIEW_REQUIRED**. Show that the broad-only **−13%** crosses the provisional **−10%** paper trigger on its own. Walmart adds about 1.96 basis points of loss and affects evidence clearance. The broad shock drives the observed trigger, and the optimizer and fixed headline actions stay separate. |
| 2:10–3:30 | **Valuation basis**, verified holdings expander and integrated limitations | Historical per-share downside/base/upside **$32.40 / $36.78 / $44.00**. Show the **$27.95** proposed-WACC base sensitivity and explain the conditional diagnostic. Point to the dated holdings and the age and scope limits. |
| 3:30–5:00 | **Meridian portfolio and mandate**, annualized results, rule table and decision framework | Gross expected return **7.50%**, modeled net **7.45%**, volatility **7.82%**, and modeled hurdle **7.40%**. Explain single-transition cost treatment, sample sensitivity, and why actual holdings, costs, liquidity, issuer/derivative policy and the annual loss provision matter. |
| 5:00–6:25 | Memo reversal conditions and actual AI-readiness record | Set distinct reversal requirements. For funding, require verified holdings, liquidity, costs, mandate interpretation and an approved bounded pilot. For system approval, require clean reproduction, approved scope and assumptions, and substantively resolved material findings. Keep `REVIEW_REQUIRED` distinct from the saved `BLOCKED_MATERIAL_FINDINGS`. The published Stage 5B results are optional visual support for decision robustness. |
| 6:25–7:30 | Return to live **Committee decision**, then the memo's committee request | Ask for paper-only rehearsal, named evidence owners, and a follow-up vote. State the monitoring triggers and who checks the relevant evidence before an allocation is reconsidered. [Decision memo](docs/decision-memo.md) · [Meridian decision support](outputs/phase4a_decision_support.md) |

After recording, fill in actual timestamps, titles, durations and YouTube links in the [draft manifest](project-submission-manifest.csv), correct the transcripts, and verify grader access. Stage 8A leaves the source, original references, frozen financial outputs, published prediction and Git history intact.
