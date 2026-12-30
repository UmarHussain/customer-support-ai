# Implementation roadmap and progress tracker

**STORY-001 through STORY-025 completed.** The participant confirmed the [final submission](VALIDATION.md#final-submission) and completed the walkthrough.

## Execution order

Follow the rows in order, one requested story at a time. Every ID in **Requires** must be `COMPLETED` first. A delay blocks all dependent work, including indirect successors. AFK stories can use fixtures without participant intervention. HITL stories require personal action. For example, 015–016 can proceed after 010 while Stage 1 review is pending. Fixture replay in 022 and participant decisions in 023 both feed the genuine audit in 025.

**Part** assigns effort once. References follow the [assessment](ASSESSMENT.md) numbering. Dataset covers Part 1 creation, P1–P3 cover items or tasks, AI covers Part 2 implementation requirements, W covers Part 3 workflow and reliability, and S covers submission requirements. Important Instructions 1–5 apply throughout.

**Recommended model** suggests a Codex model and reasoning effort to select before starting each story. For Stage 1 evidence in 011 and 013, keep the same model and effort where possible so the prompt comparison is meaningful. See [SPEC §6](SPEC.md).

| Story | Recommended model | Requires | Mode | Part | Min | References | Status | Evidence |
|---|---|---|---|---:|---:|---|---|---|
| [001 Author sample data](stories/STORY-001-create-the-original-sample-dataset.md) | — | — | HITL | 1 | 40 | Dataset · S2 | COMPLETED | 2026-12-27 — [Dataset audit](VALIDATION.md) verified 29 customers and 32 complaints across seven categories. Participant confirmed review. |
| [002 Load, join and display](stories/STORY-002-load-join-and-display-customer-complaints.md) | — | — | AFK | 1 | 35 | P1 1–3,8,10 · S1 | COMPLETED | 2026-12-28 — [Loading and display](VALIDATION.md) passed 3 tests and matched all 32 complaints. Part 1 implementation and verification took about 3 minutes. |
| [003 Validate records and eligibility](stories/STORY-003-reject-invalid-records-and-assess-sample-eligibility.md) | — | 002 | AFK | 1 | 35 | Dataset · P1 3,4,11 | COMPLETED | 2026-12-28 — [Validation and eligibility](VALIDATION.md) passed 6 focused and 10 total tests. All 32 records matched. Part 1 implementation and checks took about 5 minutes. |
| [004 Normalize and categorize](stories/STORY-004-normalize-text-and-classify-complaint-categories.md) | — | 002 | AFK | 1 | 30 | P1 5,6,8,10 · P3 2 | COMPLETED | 2026-12-28 — [Category checks](VALIDATION.md) passed 5 classifier tests and 16 total. Two runs matched across 32 complaints. Part 1 implementation and verification took about 3 minutes. |
| [005 Classify urgency](stories/STORY-005-determine-complaint-urgency-and-review-requirements.md) | — | 004 | AFK | 1 | 25 | P1 7,8,10 · P3 3 | COMPLETED | 2026-12-28 · [Urgency checks](VALIDATION.md) passed 9 focused and 21 total tests. `prepare` displayed 32 priorities and 2 provisional decisions. |
| [006 Summarize complaints](stories/STORY-006-calculate-and-display-complaint-statistics.md) | — | 005 | AFK | 1 | 25 | P1 9,10,12 · P3 4,12–14 | COMPLETED | [Statistics checks](VALIDATION.md) passed 2 focused and 23 total tests. Independent counts reconciled all 32 complaints. |
| [007 Prepare exports](stories/STORY-007-complete-the-preparation-command-and-dataset-exports.md) | — | 003, 006 | AFK | 3 | 35 | P3 1 · P1 2,12 · AI 3,6 · S2 | COMPLETED | [Preparation exports](VALIDATION.md) passed 8 focused and 25 total tests. All three exports reproduced across 32 complaints; invalid inputs and a replacement failure preserved prior files as specified. |
| [008 Validate Stage 1 evidence](stories/STORY-008-load-and-validate-saved-stage-1-ai-evidence.md) | — | 007 | AFK | 3 | 35 | P3 5–6 · AI 4–5 · S3 | COMPLETED | [Stage 1 checks](VALIDATION.md) passed 6 focused and 31 total tests using isolated fixtures. |
| [009 Compare classifications](stories/STORY-009-compare-original-python-and-ai-classifications.md) | Astra Light / Sol Light | 008 | AFK | 3 | 25 | P3 6–7 | COMPLETED | [Comparison checks](VALIDATION.md) passed 4 focused and 35 total tests using isolated fixtures. |
| [010 Export comparisons and Stage 2 input](stories/STORY-010-complete-the-comparison-command-and-stage-2-input.md) | Astra Light / Sol Light | 009 | AFK | 3 | 25 | P3 4–7 · AI 3,6 | COMPLETED | [Comparison exports](VALIDATION.md) passed 3 focused and 38 total tests with isolated attempts. |
| [011 Obtain baseline](stories/STORY-011-conduct-the-initial-independent-ai-analysis.md) | Astra Medium | 001, 007 | HITL | 2 | 20 | P2 1–3,5–6 · AI 1,3,6 · S3 | COMPLETED | 2026-12-28 · [Baseline v1](AI_WORKFLOW.md) archived after participant inspection. [Checks](VALIDATION.md) matched all 32 inputs and passed 38 tests. |
| [012 Audit baseline](stories/STORY-012-evaluate-the-baseline-ai-analysis.md) | Astra High | 010, 011 | HITL | 2 | 35 | P2 1–3,5–6 · AI 4–5 · P3 6–7 | COMPLETED | 2026-12-28 · [v1 audit](VALIDATION.md) recorded 32 participant decisions, six metrics, 24 discrepancies, zero quotation warnings and 13 flagged drafts. Passed 13 focused and 38 total tests. All four exports reproduced. |
| [013 Refine prompt](stories/STORY-013-conduct-a-genuine-prompt-refinement-experiment.md) | Astra Medium | 012 | HITL | 2 | 20 | AI 1–3,6 · S3 | COMPLETED | 2026-12-29 · [v2 refinement](AI_WORKFLOW.md#stage-1-prompt-refinement) archived on identical inputs. [Checks](VALIDATION.md) passed for 32 IDs and 64 quotations, 14 focused and 38 total tests. |
| [014 Audit revision and select](stories/STORY-014-evaluate-the-refinement-and-select-stage-1-evidence.md) | Astra High | 013 | HITL | 2 | 40 | P2 1–3,5–6 · AI 2,4–5 · P3 6–7 | COMPLETED | 2026-12-29 · Participant [selected v2](AI_WORKFLOW.md#stage-1-evidence-selection). [Audit](VALIDATION.md#stage-1-revision-audit) covered 32 IDs, 23 discrepancies, zero quotation warnings and six flagged drafts. Passed 13 focused and 38 total tests. Four exports reproduced. |
| [015 Validate business links](stories/STORY-015-validate-ai-issue-groups-recommendations-and-actions.md) | Astra Medium | 010 | AFK | 3 | 35 | P3 5,8,10 · P2 4,6–7 | COMPLETED | 2026-12-29 · [Structural checks](VALIDATION.md#stage-2-structural-checks) passed 9 focused and 47 total tests. Synthetic groups covered 3 distinct complaints. All four v2 exports reproduced. About 5 minutes of Part 3 time through verification and notes. |
| [016 Validate draft selections](stories/STORY-016-validate-selected-evidence-without-final-approval.md) | Astra Medium | 015 | AFK | 3 | 30 | P3 5–7 · W 1,3–4 | COMPLETED | 2026-12-29 · [Read-only validation](VALIDATION.md#read-only-evidence-validation) passed 6 focused and 53 total tests. Both synthetic stages covered 2/2 with no file changes. About 3 minutes of Part 3 time through checks and notes. |
| [017 Obtain business analysis](stories/STORY-017-conduct-the-stage-2-business-analysis.md) | Astra High | 014 | HITL | 2 | 20 | P2 4,6–7 · AI 1,3,6 · P3 5,10 | COMPLETED | 2026-12-29 · [Capture checks](VALIDATION.md#stage-2-input-inspection) reconciled 32 complaints. Participant archived Stage 2 v1 and paired it with Stage 1 v2 in an incomplete review. Passed 18 focused and 53 total tests. About 26 minutes of Part 2 time from preparation through capture, including the participant pause. |
| [018 Audit business findings](stories/STORY-018-verify-business-findings-against-original-complaints.md) | Astra High | 016, 017 | HITL | 2 | 35 | P2 4,6–7 · AI 4–5 · P3 8,10 | COMPLETED | 2026-12-29 · Participant [checked all findings](VALIDATION.md#stage-2-business-findings-audit) and retained Stage 1 v2 and Stage 2 v1 with caveats. Reconciled 32 complaints, 25 issues and six actions. Passed 21 focused and 53 total tests. |
| [019 Enforce exclusions](stories/STORY-019-enforce-review-decisions-and-exclusion-rules.md) | Astra High | 016 | AFK | 3 | 35 | P3 5,9–10 · W 3–4 | COMPLETED | 2026-12-29 · [Synthetic review checks](VALIDATION.md#review-decisions-and-exclusions) passed 8 focused and 61 total tests. Comparisons and all 19 tracked data, AI and output files stayed unchanged. About 5 minutes of Part 3 time through checks and notes. |
| [020 Rank issues and check readiness](stories/STORY-020-rank-verified-issues-and-enforce-reporting-prerequisites.md) | Astra Medium | 019 | AFK | 3 | 30 | P3 8–10,15–17 | COMPLETED | 2026-12-29 · [Ranking and readiness](VALIDATION.md#issue-ranking-and-reporting-readiness) passed 7 focused and 68 total tests. Five synthetic issues reconciled to 20 complaints. Genuine review remains open. About 4 minutes of Part 3 time through checks and notes. |
| [021 Generate report](stories/STORY-021-generate-the-verified-management-report.md) | Astra Medium | 020 | AFK | 3 | 35 | P3 8–17 · S5 | COMPLETED | 2026-12-29 · [Report checks](VALIDATION.md#management-report) passed 3 focused and 71 total tests. Five sections verified on temporary fixtures. Genuine report blocked by open review. About 5 minutes of Part 3 time through checks and notes. |
| [022 Replay offline](stories/STORY-022-reproduce-the-complete-system-offline.md) | Astra Medium | 021 | AFK | 3 | 30 | P3 1–17 · W 1–2 | COMPLETED | 2026-12-29 · [Offline replay](VALIDATION.md#offline-replay) passed 6 focused and 74 total tests. Eight synthetic files matched repeated and individual runs. Genuine review remains open. About 4 minutes of Part 3 time through checks and notes. |
| [023 Complete review and select replies](stories/STORY-023-complete-participant-review-and-select-safe-replies.md) | Astra High | 018, 019 | HITL | 3 | 25 | P3 5,9–10 · W 3–4 | COMPLETED | 2026-12-29 · Participant completed [v2/v1 review](VALIDATION.md#participant-review-and-reply-selection). Verified 15 field exclusions, four unsent drafts and all 32 assignments. Passed 14 focused and 74 total tests. Active review time unknown across the participant pause. |
| [024 Consolidate documentation](stories/STORY-024-complete-evaluator-documentation-and-reliability-guidance.md) | Astra Light / Sol Light | 014, 018, 022 | AFK | 3 | 30 | W 1–5 · S4,6 | COMPLETED | 2026-12-29 · [Evaluator checks](VALIDATION.md#evaluator-checks) verified CLI help, 110 documentation links and both attempts’ agreement counts. Passed 23 focused and 74 total tests. Genuine report and replay checks remain pending. About 5 minutes of Part 3 time through checks and notes. |
| [025 Verify and explain submission](stories/STORY-025-verify-the-final-submission-and-explain-the-solution.md) | Astra High | 022, 023, 024 | HITL | 3 | 40 | P3 1–17 · W 1–5 · S1–6 | COMPLETED | 2026-12-30 · Participant confirmed all five submission checks and answered seven walkthrough questions. [Final checks](VALIDATION.md#final-submission) passed 38 focused and 74 total tests. Eight files matched across genuine v2/v1 runs. All 146 links resolved in the 50-file ZIP. Active Part 3 time across the review pause is unknown. |

Keep queued work `NOT_STARTED`. Use `IN_PROGRESS` when started and `BLOCKED` for an impediment, recording the cause and next action. In Evidence, replace the dash with dated observed results or links to checks, attempt IDs and participant decisions as applicable. Record gaps. Set `COMPLETED` only after all criteria pass, applicable focused tests, discovery and commands succeed, no known regression remains, and story checkboxes, documentation, limitations and evidence are current. Follow [AGENTS.md](../AGENTS.md).

## Ten-hour budget

Original minutes include verification and notes. Estimates exceed the allocation by **170 minutes (2h 50m)**. No part has spare time.

| Assessment part | Marks | AFK min | HITL min | Estimate min | Budget min | Over min |
|---|---:|---:|---:|---:|---:|---:|
| 1 Python | 25 | 150 | 40 | 190 | 150 | +40 |
| 2 AI | 20 | 0 | 170 | 170 | 120 | +50 |
| 3 Integration | 55 | 345 | 65 | 410 | 330 | +80 |
| **Total** | **100** | **495** | **275** | **770** | **600** | **+170** |

Full scope needs a 22% reduction in estimated time. Feasibility is unproven. Protect roughly 120 minutes **within** the 600 for checks and documentation, including 70 for 024–025 and about 50 spread across earlier work. Track actual minutes by part and reforecast after 006, 010, 014 and 018.

After 006, all six Part 1 stories are complete. The remaining estimates are 170 minutes for Part 2 and 410 minutes for Part 3 (580 minutes total). Recorded Part 1 durations are incomplete, so an exact remaining overall budget cannot yet be calculated. The remaining estimates still require reductions to meet the ten-hour limit.

After 010, remaining estimates total 460 minutes (170 for Part 2 and 290 for Part 3). This fits ten hours only if work through 010 took at most 140 minutes. Actual durations are incomplete. STORY-010 took about 5 minutes of Part 3 time including checks and notes.

After 014, remaining estimates total 345 minutes (55 for Part 2 and 290 for Part 3). This fits ten hours if work through 014 took at most 255 minutes. Earlier durations are incomplete. STORY-014 took about 21 minutes of elapsed Part 2 time through selection and replay, including review pauses.

After 018, remaining estimates total 225 minutes, all in Part 3. This fits ten hours if work through 018 took at most 375 minutes. Earlier durations are incomplete, so remaining time cannot be confirmed. STORY-018 took about 5 minutes of Part 2 time through participant review and notes.

- **Part 1** — Skip exact frequency balancing. Use plain display, compact rules and one reusable summary.
- **Part 2** — Use one interaction per version when reliable. Focus the revision on one observed weakness and group repeated explanations after checking every finding.
- **Part 3** — Reuse file protection, comparison and command logic. Keep reporting simple and write notes as checks run.
- **If still over** — Prioritize the assessed path from source data through genuine refinement, verified recommendations and offline reporting. Seek approval before cutting approved scope. At minute 530 protect the final 70 minutes for documentation and eligible checks. If prerequisites are missing, record blockers and incomplete deliverables. Never waive review or claim readiness.

## Participant checkpoints

Follow [SPEC §§6–8](SPEC.md) for evidence and review. Before every AI submission inspect the prompt, allowlisted input and free text. Stop on sensitive content. Preserve exact prompts, snapshots and raw responses including failures, with distinct IDs for retries and revisions.

- **001** — Personally author both fictional CSVs and audit coverage, privacy and independent labels.
- **011–014** — Obtain a baseline and run automated comparison before contextual review. Check every finding against originals, including agreements. Preserve metrics and observations before replacing exports. Refine in a fresh conversation on identical inputs with fixed rules, repeat checks and justify selection.
- **017–018** — Reconcile Stage 2 input, obtain the analysis and draft an incomplete review for the exact pair. Run `report --validate-only` before auditing every group and proposal. Replace unsupported groupings. A changed pair requires a fresh review and renewed checks.
- **023** — Revalidate, document exclusions and select safe drafts. Only the participant can complete `ai/review.json`. Keep replies unsent.
- **025** — Personally reconcile genuine offline results, inspect the package and explain the solution independently.

## Final submission checklist

Use [SPEC §9](SPEC.md) and record the inventory and observed checks in `docs/VALIDATION.md`.

- [x] **S1** Include `main.py` and `customer_support/`. Record the tested Python version and run test discovery.
- [x] **S2** Include both original CSVs and the joined original and processed exports. Check wording, labels and totals.
- [x] **S3** Include exact AI attempt bundles and applicable review decisions. Keep synthetic fixtures separate.
- [x] **S4** Include `docs/AI_WORKFLOW.md` covering refinement, reliability, privacy and future staff assistance.
- [x] **S5** Reconcile `outputs/management_report.md` with originals, rankings, actions, exclusions and selected drafts.
- [x] **S6** Verify `README.md`, validation notes and links. Explain implementation, discrepancies and limitations.
- [x] In a clean offline copy, compare individual command results with repeated `all` runs using genuine selections. Check all six outputs and both working inputs. Confirm originals and evidence remain unchanged.
- [x] Inspect every artifact for privacy. Exclude environments, caches, Git metadata, agent instructions, progress files (including this tracker and stories), exercises and historical prompts.
