# Stage 5B — Locked Changed-Input Record workflow

The course requires **one complete experiment** with a student-authored AI-off prediction **committed to GitHub before the changed case runs**. It calls for the old and new values and units, predicted and observed direction, effect on the decision, and diagnosis of any mismatch. The separate cross-component test is documented in Stage 3C. The December 7 AI review is separate evidence. [Capstone brief](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/capstone-integrated-financial-analysis-system.md) · [Student checklist](https://raw.githubusercontent.com/CinderZhang/FIN43900-Fall2026/main/projects/major-project-student-checklist.md) · [Stage 5A report](../CAPSTONE_STAGE5A_REPORT.md)

## Eligible experiments

Choose **one** input and one new value independently. Stay within the existing financial and input conventions. Each row below identifies a path used by the integrated CLI, with fields to compare and no predicted outcome.

| Experiment | Exact input and baseline | Outputs to compare after the lock |
|---|---|---|
| Walmart downside gross-margin assumption | `corporate/walmart/walmart_project1_v3_final_scenarios.py` → `SCENARIOS["Downside"]["gross_margin_shift"] = -0.001`, a decimal additive shift of **−10 bp** to gross margin on net sales in each forecast year. Change only that entry. | Historical-WACC downside valuation, `walmart_repricing`, selected portfolio isolated Walmart return and dollar loss, combined return and dollar loss, risk-review status and the two recommendations. Record model feasibility and evidence gates if the new case is invalid. |
| Walmart downside revenue-growth assumption | Same file → `SCENARIOS["Downside"]["growth_shift"] = -0.005`, a decimal additive shift of **−50 bp** in each forecast year, applied by the existing code to both net sales and membership/other income growth. This is one shared scalar. Choose this only if that joint interpretation matches your question. | Same corporate, portfolio and decision outputs as the gross-margin case. |
| Broad equity stress severity | `config/integrated_risk.json` → `broad_equity_shock = -0.25`, a **−25%** instantaneous equity price shock. The current input validator accepts a negative decimal from −1 inclusive to 0 exclusive. Change only this field. | Selected portfolio broad return, incremental Walmart return, combined return and dollar loss, paper-review status and the two recommendations. Record comparison fields that remain unchanged as useful controls. |
| Holdings age gate | `config/integrated_risk.json` → `max_holdings_age_days = 90` **calendar days**. The July 31 snapshot is **66 days old** at the October 5 cutoff. The gate treats the configured maximum as inclusive. This is an evidence-gate experiment. Choose a value that tests the boundary meaningfully without changing the original filing or any dates. | Holding validity and evidence issues, availability of isolated and combined outputs, the broad-only diagnostic, and the review status and recommendations. Record unavailable values as unavailable. |

The source files remain unchanged. The proposed WACC sensitivity is display-only for the overlay, and changing the cutoff alone would conflict with Meridian's frozen decision date. A new live GenAI request, change to an analyst disposition, or rerun of an existing regression is a different activity. Use the integrated exporter for the new locked record.

## Baseline identifiers

- Application/history tip at preparation `4a1c7943ed2f6ea8300eac421ec50877f882e4b0` on `main`.
- Historical decision cutoff October 5, 2026. Shared baseline financial artifact [integrated_review.json](../outputs/integrated_review.json), SHA-256 `ac6656fe0e3c5f648e0e06efcc4ba65eb9455c73a98bfe34cfd256c27221b655`. Stage 5A verified both December 7 downloads against these bytes.
- Compare the modeled portfolio row with `kind = "provisional_model_portfolio"`. Its baseline is **48% BIL / 52% VT**, with combined stress **−13.0196%**. The deterministic review status is **REVIEW_REQUIRED** and recommendations are **HOLD funded deployment** and **REVISE before decision-use approval**. The prior manual AI evidence gate is a separate object and should stay outside this experiment.

## Existing course repository and review-only import

The GitHub web snapshot shows a public repository with default branch `main`, 89 commits at crawl time, a root `README.md`, course `docs/`, and root-level Walmart and lab materials. The snapshot predates the reported new folder. The current tree, Project 2 layout, and `Capstone Project/` contents could not be confirmed by the web view. Direct Git transport in the managed environment was blocked by DNS. Check the current tree in the real clone before making the import. [Published repository](https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research)

The local migration to `.git` is verified. `main` retains the five original commits through `4a1c7943ed2f6ea8300eac421ec50877f882e4b0`. The local history audit screened those five commits and 181 distinct path/blob pairs for excluded paths, credential patterns and the configured key when present. It flagged none. This is a screening of the incoming Capstone history, with the known synthetic test placeholder accounted for. It gives no guarantee about secrets outside the checked patterns or about the pre-existing remote history. Because the destination is public, review the accepted AI record, local evidence and author metadata for any material you do not intend to publish.

Use a **separate clone** of the course repository. Preserve the remote tip as the first merge parent and the exact Capstone tip as the second. Read the committed Capstone tree under `Capstone Project/`. This preserves original commit IDs on both sides and confines Capstone's README, app, tests and evidence to the folder. A local rehearsal verified the approach with a root README, Project 2 README and an existing folder placeholder. The actual remote merge has not been attempted.

### 1. Check the source history

From the standalone local Capstone root in macOS Terminal:

```sh
git status --short --branch
python3.12 -B scripts/check_capstone_publication.py HEAD
```

The scanner's first version self-flagged the literal it used to recognize a synthetic test fixture. The fix handles that string only in the exact historical scanner blob and the existing test fixture, and still scans all other content and any configured key. Commit `933998e` remains in history. If the scanner fix and workflow update are still local edits, stage only those two files and commit them in ordinary Terminal before preparing the import. The managed environment could not write the local Git index.

```sh
git add -- scripts/check_capstone_publication.py docs/STAGE5B_WORKFLOW.md
git diff --cached --check &&
git commit -m "Fix publication scan and preserve existing Capstone placeholder" &&
python3.12 -B scripts/check_capstone_publication.py HEAD
```

Stop on a failed check. Keep credentials, `.env`, virtual environments, `Reference/`, caches and disposable copies outside the committed tree. Review the curated evidence for public release separately.

### 2. Clone and prepare the two-parent import locally

Run from the standalone Capstone directory. This fetches from GitHub and the local repo, then creates a local review branch. **Nothing in this block pushes.**

```sh
(
  set -eu
  source_root="$(pwd -P)"
  test -z "$(git status --porcelain)"
  python3.12 -B scripts/check_capstone_publication.py HEAD
  source_tip="$(git rev-parse HEAD)"
  review_root="$(mktemp -d "${TMPDIR:-/tmp}/fin439-course-review.XXXXXX")"
  printf 'Review clone: %s\n' "$review_root/repo"
  git clone https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research.git "$review_root/repo"
  cd "$review_root/repo"
  git log -8 --oneline origin/main
  git ls-tree --name-only origin/main
  git ls-tree -r --name-only origin/main -- 'Capstone Project'
  git log -5 --oneline origin/main -- 'Capstone Project' README.md project2 'Project 2'
  test "$(git cat-file -t 'origin/main:Capstone Project')" = tree
  git switch -c capstone-import-review origin/main
  published_base="$(git rev-parse HEAD)"
  placeholder='Capstone Project/README.md'
  preserved='Capstone Project/docs/course-folder-placeholder-README.md'
  if git cat-file -e "HEAD:$placeholder" 2>/dev/null; then
    test "$(git cat-file -t "HEAD:$placeholder")" = blob
    placeholder_blob="$(git rev-parse "HEAD:$placeholder")"
    if test "$placeholder_blob" != "${CAPSTONE_PLACEHOLDER_SHA:-}"; then
      printf 'STOP: inspect the existing Capstone README. Its blob is %s.\n' "$placeholder_blob"
      exit 1
    fi
    test ! -e "$preserved"
    test ! -L "$preserved"
    mkdir -p 'Capstone Project/docs'
    git mv -- "$placeholder" "$preserved"
    test "$(git rev-parse ":$preserved")" = "$placeholder_blob"
    git commit -m "Preserve reviewed course Capstone folder placeholder"
    git diff --exit-code "$published_base" HEAD -- . ":(exclude,top)$placeholder" ":(exclude,top)$preserved"
  fi
  remote_base="$(git rev-parse HEAD)"
  git fetch --no-tags "$source_root" refs/heads/main:refs/capstone-source/main
  test "$(git rev-parse refs/capstone-source/main)" = "$source_tip"
  git merge --allow-unrelated-histories -s ours --no-commit "$source_tip"
  git read-tree --prefix='Capstone Project/' -u "$source_tip"
  git diff --cached --check -- . ':(exclude,top)Capstone Project/docs/**'
  test -z "$(git diff --cached --name-only -- . ':(exclude,top)Capstone Project/**')"
  test -z "$(git diff --cached --name-only --diff-filter=CDMRTUXB)"
  git diff --cached --stat
  git commit -m "Import Capstone under Capstone Project with original history"
  test "$(git rev-parse HEAD^1)" = "$remote_base"
  test "$(git rev-parse HEAD^2)" = "$source_tip"
  test -z "$(git diff --name-only "$remote_base" HEAD -- . ':(exclude,top)Capstone Project/**')"
  test -z "$(git diff --name-only --diff-filter=CDMRTUXB "$remote_base" HEAD)"
  git merge-base --is-ancestor "$published_base" HEAD
  git merge-base --is-ancestor "$remote_base" HEAD
  git merge-base --is-ancestor "$source_tip" HEAD
  git status --short --branch
)
```

If the directory check fails, inspect the branch and exact folder spelling. If the block reports an existing README, inspect it in the printed review clone with `git show 'origin/main:Capstone Project/README.md'`. If you personally confirm it is only your disposable folder placeholder and contains no private information or credentials, rerun the block from the standalone Capstone root after setting `export CAPSTONE_PLACEHOLDER_SHA='<the exact blob reported by STOP>'`. Use the SHA from the inspected file. The fresh clone moves those exact bytes to `Capstone Project/docs/course-folder-placeholder-README.md` in a separate local commit and then imports the real README. If the old README contains substantive material or the blob has changed, stop and review it. For any other overlapping path, the prefix read refuses to overwrite the tracked path. In that disposable clone, `git merge --abort` cancels a failed import. A disjoint placeholder such as `.gitkeep` can stay in place.

### Review checkpoint

In the printed clone, inspect `git diff origin/main...HEAD --stat`, `git log --graph --oneline --all`, and `git status --short --branch`. Confirm all changes relative to the published base are under the intended folder. The only allowed change to an existing path is the reviewed Capstone README placeholder, preserved byte-for-byte under its archive name. Verify root and previous-project READMEs stayed intact and no confidential data is included. The committed [validation and AI-use record](validation-and-ai-use.md) remains in that folder. Final Capstone submissions such as the decision memo and supporting videos still follow the course checklist. **Stop here for review.**

## Stop here for the student-authored prediction

Choose the experiment and new value, switch off AI, and **independently write** the pre-run section of `docs/validation-and-ai-use.md`. It should contain:

- Date, author, experiment question, base commit and baseline source/hash.
- One exact input path and field, old and new values with units, model context and what stays fixed.
- Selected output fields, the expected direction of each, and your financial reasoning. State what you expect for the review status and both recommendations, including your reason if you expect an unchanged decision.
- The planned execution command. Leave actual outcomes, run timestamp, and diagnosis for the post-run section.

No prediction text, changed parameter, or result has been prepared.

## After review and your independent prediction, publish the lock

In the **review clone root** on `capstone-import-review`, publish only after reviewing the import and writing the prediction independently. The destination record is `Capstone Project/docs/validation-and-ai-use.md`. Keep unrelated changes out of the commit.

```sh
(
  set -eu
  git status --short --branch
  git add -- 'Capstone Project/docs/validation-and-ai-use.md'
  git diff --cached --check
  git diff --cached --name-only
  git diff --cached -- 'Capstone Project/docs/validation-and-ai-use.md'
  git commit -m "Lock student AI-off prediction before capstone experiment"
  git fetch origin main
  git merge-base --is-ancestor origin/main HEAD
  git push -u origin capstone-import-review

  lock="$(git rev-parse HEAD)"
  remote_tip="$(git ls-remote origin refs/heads/capstone-import-review | awk '{print $1}')"
  test "$lock" = "$remote_tip"
  printf '%s\n' "$lock"
)
```

Stop on a failed check, stale remote base, or different branch tip. Verify the prediction on GitHub at `https://github.com/olianaozbaki-ctrl/WMT-Ticker---Research/blob/<lock-SHA>/Capstone%20Project/docs/validation-and-ai-use.md` before execution. Save the lock SHA and the publication confirmation time. For a pull request to `main`, use **Create a merge commit** so both histories remain reachable by their original IDs. Squash or rebase would defeat that requirement. Never force-push or rewrite the published lock.

## Execution commands for later use only

Run only after the student-authored prediction exists at the verified GitHub commit. In the review clone root, use the standalone Capstone's installed interpreter by assigning its absolute path to `runner`. The run uses the committed nested Capstone directory, and the AI environment is unset inside the command.

```sh
course_root="$PWD"
lock="$(git rev-parse HEAD)"
runner="/absolute/path/to/standalone/Capstone Project/.venv/bin/python"
work="$(mktemp -d /tmp/fin439-locked.XXXXXX)"
git clone --no-local "$course_root" "$work/repo"
git -C "$work/repo" switch --detach "$lock"
printf 'Disposable Capstone: %s\n' "$work/repo/Capstone Project"
```

Make exactly the input edit recorded in your prediction in that disposable nested folder. Then inspect the diff and run:

```sh
git -C "$work/repo" status --short
git -C "$work/repo" diff --check
git -C "$work/repo" diff -- > "$work/changed-input.diff"
(
  cd "$work/repo/Capstone Project" || exit 1
  test "$(git rev-parse HEAD)" = "$lock" || exit 1
  test "$(git -C "$course_root" ls-remote origin refs/heads/capstone-import-review | awk '{print $1}')" = "$lock" || exit 1
  unset GENAI_API_KEY GENAI_MODEL GENAI_BACKEND
  PYTHONPATH=src "$runner" -B -m scripts.generate_integrated_review \
    --output "$work/changed-review.json"
) > "$work/run.log" 2>&1
run_code=$?
printf '%s\n' "$run_code" > "$work/run.exit"
shasum -a 256 'Capstone Project/outputs/integrated_review.json' "$work/changed-input.diff" "$work/run.log"
if test -f "$work/changed-review.json"; then
  shasum -a 256 "$work/changed-review.json"
fi
```

## Post-run record for later completion

Add the run timestamp/time zone, command and runtime versions, lock permalink, exact input diff, output/log paths and hashes, and actual values and direction for the same fields you predicted. Compare prediction and observation, diagnose any discrepancy or validation block, and state the effect on the financial action and system-use recommendation. Preserve failed attempts as such and do not rewrite the prediction. Append the evidence to `docs/validation-and-ai-use.md` in a later commit. Link credential-free supporting artifacts and attach the matching Markdown record as required by the course.
