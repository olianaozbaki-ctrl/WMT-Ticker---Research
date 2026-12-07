# Stage 5B — Locked Changed-Input experiment

The broad equity shock changed from **−25% to −35%**. For Meridian's **48% BIL / 52% VT** model portfolio, the combined loss increased from **$13,019,603.04 to $18,216,989.30**, while the incremental Walmart loss fell from **$19,603.04 to $16,989.30**. Risk review remained **REVIEW_REQUIRED**, with **HOLD funded deployment** and **REVISE before decision-use approval** unchanged.

## Lock, execution, and input isolation

- **Published pre-run prediction:** [`32d677179edb84bc1be93c8e240bff57d75784b0`](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/32d677179edb84bc1be93c8e240bff57d75784b0/Capstone%20Project/docs/validation-and-ai-use.md). The review clone records that SHA in its remote-tracking branch, and the disposable checkout used the same SHA. Its local author timestamp was December 7, 2026 at 12:44:04 PM EST. That timestamp is commit metadata, not a separately verified push time.
- **Baseline lineage:** The published record identifies `b186b6cf55c6f5f0436375075a171676349dadee` as the pre-run baseline commit. The locked tree's baseline export exactly matches the preserved local [baseline](outputs/integrated_review.json), SHA-256 `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`.
- **Execution:** December 7, 2026 at **12:46:51 PM EST**, Python **3.12.4**, exit **0**, as recorded in the saved log and exit file. The locked record specifies `PYTHONPATH=src "$runner" -B -m scripts.generate_integrated_review --output "$work/changed-review.json"`. The provided run log records time and interpreter.
- **One changed input:** The disposable checkout's sole worktree change was `Capstone Project/config/integrated_risk.json`, with `broad_equity_shock` moving from `-0.25` to `-0.35` (−10 percentage points). The full checkout diff matches the saved patch, and the parsed configurations match after accounting for that one field. No model was rerun during documentation.
- **AI and waiver disclosure:** The published prediction states that ChatGPT assisted with experiment selection, developing the prediction, and drafting the record. The student reports the instructor waived the AI-off prediction requirement. The waived condition is recorded as student-reported. No independent confirmation from the instructor was supplied. [Course brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md)

## Actual comparison

Loss dollars are positive magnitudes. Changes are changed case minus baseline, calculated before rounding.

| Modeled portfolio measure | Baseline | Changed case | Difference |
|---|---:|---:|---:|
| Broad equity stress return | −13.0000% | −18.2000% | −5.2000 pp |
| Broad equity loss | $13,000,000.00 | $18,200,000.00 | +$5,200,000.00 |
| Incremental Walmart loss in joint scenario | $19,603.04 | $16,989.30 | −$2,613.74 |
| Combined stress return | −13.0196% | −18.2170% | −5.1974 pp |
| Combined portfolio loss | $13,019,603.04 | $18,216,989.30 | +$5,197,386.26 |
| Walmart look-through exposure | 0.219255% | 0.219255% | Unchanged |
| Isolated Walmart loss | $26,137.38 | $26,137.38 | Unchanged |

The other comparison portfolios also retained their weights. Combined returns for equal weight moved from **−6.2594% to −8.7582%**, and for the 60/40 benchmark from **−15.0226% to −21.0196%**. The control variables were the **$100M** modeled portfolio, all portfolio weights, the **October 5, 2026** cutoff, the **−10%** provisional review trigger, the **90-day** holding age limit, the same historical VT filing and **0.4216447%** holding weight, and Walmart's valuation cases, assumptions, and **−11.9210%** hypothetical repricing. No evidence issues were reported in either deterministic export. The prior AI evidence-review state is separate from this experiment.

**Comparison with the prediction.** All recorded directions and unchanged decisions matched. The broad equity loss moved from 13.0% to 18.2% in magnitude, as predicted. The projected combined loss of approximately $18.2M was within **$16,989.30** of the observed value. That residual is the incremental Walmart overlay. Standalone Walmart valuation, exposure and isolated loss stayed constant, and the incremental loss decreased as predicted.

**Why the incremental loss fell.** The model first applies the common equity shock to the whole VT sleeve. It then applies the fixed Walmart-specific repricing to the remaining Walmart position. The issuer overlay therefore uses **75%** of the original Walmart exposure in the baseline and **65%** in the changed case. This reduces the overlay by **$2,613.74**. Since **52%** of the portfolio is in VT, the extra 10-point broad shock adds **$5.2M** in broad losses. The smaller overlay offsets only part of that increase, leaving a **$5,197,386.26** higher combined loss.

## Preserved evidence and SHA-256

| Artifact | SHA-256 |
|---|---|
| [Changed review](docs/evidence/stage5b/changed-review.json) | `6bacebe6b9f8062d0553cd6623fc8937392cea66a319c933a7aaf230a786f96e` |
| [Input diff](docs/evidence/stage5b/changed-input.diff) | `62456a324114b9a51a7588420f1173843aca9b437510140aaa69d266fd5dfd46` |
| [Execution log](docs/evidence/stage5b/run.log) | `b7dd22d9afe3d9e824d3176cd8299618bbfd4622ecb629ddec8155ab19ac8792` |
| [Exit status](docs/evidence/stage5b/run.exit) | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |

The four evidence files are byte-identical to the supplied originals. The [verification log](docs/evidence/stage5b/verification.log) also confirms the locked checkout, baseline digest, and all 148 reference hashes. The completed [validation record](docs/validation-and-ai-use.md) preserves the exact published Pre-Run Prediction.

## Transfer and commit the results separately

From the writable standalone Capstone directory in macOS Terminal, run the following only after reviewing the prepared files. The block stops unless the review clone is clean and still on the locked commit. It copies only the completed documentation and evidence inside the Capstone subdirectory.

```sh
(
  set -eu
  repo="$HOME/fin439-course-review.Q9E35q/repo"
  dest="$repo/Capstone Project"
  lock=32d677179edb84bc1be93c8e240bff57d75784b0
  test "$(git -C "$repo" branch --show-current)" = capstone-import-review
  test "$(git -C "$repo" rev-parse HEAD)" = "$lock"
  test -z "$(git -C "$repo" status --porcelain)"
  test ! -e "$dest/docs/evidence/stage5b"
  test ! -e "$dest/CAPSTONE_STAGE5B_REPORT.md"
  mkdir -p "$dest/docs/evidence/stage5b"
  cp CAPSTONE_STAGE5B_REPORT.md "$dest/"
  cp docs/validation-and-ai-use.md "$dest/docs/"
  cp docs/evidence/stage5b/{changed-review.json,changed-input.diff,run.log,run.exit,verification.log} \
    "$dest/docs/evidence/stage5b/"
  git -C "$repo" add -- 'Capstone Project/CAPSTONE_STAGE5B_REPORT.md' \
    'Capstone Project/docs/validation-and-ai-use.md' 'Capstone Project/docs/evidence/stage5b'
  git -C "$repo" diff --cached --stat
  git -C "$repo" diff --cached -- 'Capstone Project/docs/validation-and-ai-use.md'
)
```

Review the staged evidence and confirm the Pre-Run Prediction is unchanged. The exact patch artifact is intended to retain its original formatting. Make a separate local results commit:

```sh
repo="$HOME/fin439-course-review.Q9E35q/repo"
git -C "$repo" diff --cached --check -- . ':(exclude,top)Capstone Project/docs/evidence/stage5b/changed-input.diff' &&
git -C "$repo" commit -m "Document locked changed-input experiment results" &&
git -C "$repo" log -2 --oneline
```

Stop before pushing. The lock remains a separate ancestor commit.
