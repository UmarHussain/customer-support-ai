# Validation

## Final submission

**2026-12-29 · Python 3.14.4 · Stage 1 `v2` and Stage 2 `v1`.** The [management report](../outputs/management_report.md) reproduced from the [participant’s decisions](../ai/review.json). Earlier entries describe the state at each check, including runs before the review was complete.

### Delivery inventory

The delivery copy uses an explicit list of 50 files. Extract it before running the [offline commands](../README.md#reproduce-the-outputs-offline).

| Requirement | Included files |
|---|---|
| S1 · Python | [main.py](../main.py), all 12 Python files in [customer_support](../customer_support/) and 12 [test modules](../tests/) matching `test_*.py`. Synthetic examples stay in tests. |
| S2 · Data | [Customers](../data/customers.csv), [complaints](../data/complaints.csv), [joined originals](../outputs/original_customer_complaints.csv) and [processed rows](../outputs/processed_complaints.csv). |
| S3 · AI evidence | Exact `prompt.md`, `input.json` and `response.txt` in [Stage 1 v1](../ai/stage_1/v1/), [Stage 1 v2](../ai/stage_1/v2/) and [Stage 2 v1](../ai/stage_2/v1/), plus [review](../ai/review.json) and both working inputs for [Stage 1](../ai/stage_1/current_input.json) and [Stage 2](../ai/stage_2/current_input.json). |
| S4 · Workflow | [AI workflow](AI_WORKFLOW.md), with the [assessment](ASSESSMENT.md) and [specification](SPEC.md) for reference. |
| S5 · Report | [Management report](../outputs/management_report.md) with ranked issues, proposed actions and four unsent drafts. |
| S6 · Explanation and checks | [README](../README.md), these validation notes, [comparisons](../outputs/classification_comparison.csv), [discrepancies](../outputs/discrepancies.csv) and [agreement rates](../outputs/agreement_summary.csv). |

The list excludes environments, caches, Git files, agent instructions, progress tracking, exercises, history, backups and separate synthetic CSV fixtures. The customer source uses fictional example-domain addresses and placeholder phones. The joined and processed views retain names and order details for local assessment. Inspection of both AI inputs, archived attempts, review, comparisons and report found no customer identities, contact details, order identifiers or resolution descriptions. Only the dedicated inputs and prompts were intended for AI use. Free text still needs inspection before sharing.

### Genuine offline replay

The existing environment passed 38 focused tests across `test_prepare`, `test_compare`, `test_validate_only`, `test_review`, `test_reporting_readiness` and `test_report`. Full discovery passed 74 tests. The [baseline and revision results](#agreement-and-coverage) and contextual notes were in place before refreshing exports.

Two temporary copies started with only application code, the two sources, three archived attempts and the review. One ran `prepare`, `compare --stage1 v2`, `report --validate-only` and `report` through `python main.py`. The other ran `python main.py all` twice. Every command returned 0. Validation alone changed no files. Both stages covered 32/32 complaints. Both combined runs matched the individual run byte for byte across five CSVs, the report and both working inputs. All starting files stayed unchanged. In the project, `all` added the report and reproduced the seven existing exports unchanged.

An independent read checked all five CSV headers, all 32 joins, original wording and labels, both input allowlists and the archived snapshots. It reproduced six agreement counts per version, 24 v1 and 23 v2 discrepancies, and 64 literal excerpts per version. The selected comparison keeps excluded labels visible. Replay verifies the saved results only. A fresh AI response can differ.

### Report reconciliation

- **Sample.** Of 29 customers, 27 submitted one complaint, one submitted two and one submitted three. The 32 records span seven original categories, ratings 1–5, three channels and both resolution states. Original HIGH/MODERATE/LOW counts of 10/13/9 show no severe imbalance. Python counted 5/17/10, including provisional MODERATE for C-120046 and C-120092. The [statistics](#complaint-statistics) match the report, including a mean of 2.53 and 13 resolved (40.62%). The 19 open cases split 4/12/3. Recorded resolution can be misleading, as the card request and delivery update in C-120049 illustrate.
- **Coverage.** The [six recurring groups](#recurring-issues) cover 13 complaints. The [19 singletons](#individual-issues) bring the total to 32 with no overlap. The six [action chains](#recommendations-and-actions) each lead to a distinct recurring group. Recommendations, actions, owners and timeframes match the saved proposals after exclusions. No outcome has been measured.
- **Ranking.** Duplicate billing (ISS001) and disputed or unfamiliar charges (ISS004) each have two open HIGH cases. C-120025 and C-120026 are open, while C-120071 is resolved. That third HIGH puts billing ahead of C-120034 and C-120061. Four other groups tie at zero HIGH and two complaints each. Account profile information changes (ISS006) comes third alphabetically. Both members are LOW. The mixed-category warning reflects an email update and a displayed-name change. The participant accepted the common request and excluded the unsupported description.
- **Safety.** The [15 exclusions](#participant-decisions) leave the source evidence intact. The report omits both rejected issue descriptions, REC004’s rationale and the outcomes for ACT002 and ACT005. The four selected replies match the saved drafts exactly. They cover address verification, two failed headphone resets, disputed receipt and a potentially unauthorized purchase. None requests private details or guarantees a remedy. No reply was sent.

### Walkthrough

Trace C-120026 from the original CSV to the report. Python joins by customer ID, preserves the wording and compares normalized phrases. “Billed twice” wins the category tie with the delayed order and supplies HIGH impact. The original says DELIVERY and MODERATE. The [saved AI result](../ai/stage_1/v2/response.txt) gives PAYMENT and MODERATE. Grouping it once under ISS001 prevents double counting. ACT001 proposes checking the charge type because the wording leaves it open.

For a counterexample, C-120109 received three MODERATE labels. A device returned after removal, so the participant flagged the security risk and excluded the AI priority and draft. The Python count stays unchanged. This is why [file replay](AI_WORKFLOW.md#future-staff-assistant), quotation checks and agreement cannot replace contextual review.

## Evaluator checks

**2026-12-29 · Documentation check before final replay.** The participant had completed the [paired review](#participant-review-and-reply-selection). The [report](#management-report) and [replay](#offline-replay) commands initially stopped on an incomplete review. The first successful eight-file replay used synthetic evidence.

| Evidence | What the checks established |
|---|---|
| [Stage 1 v1](#agreement-on-v1) | 32 results, 24 discrepancies and 13 flagged drafts. The [discrepancy analysis](#interpreting-the-v1-discrepancies) separates missing rule phrases from different readings of urgency. |
| [Stage 1 v2](#stage-1-revision-audit) | 32 results, 23 discrepancies and six flagged drafts. [Ownership checks improved](#reply-wording-and-evidence), but the priority excerpt weakened for C-120037 and [full agreement hid an escalation risk](#what-changed) for C-120109. |
| [Stage 2 v1](#stage-2-business-findings-audit) | Six recurring issues and 19 singletons cover 32 complaints. The [action review](#recommendations-and-actions) traces proposals to complaints and explains limits on causal claims. |
| [Participant decisions](#participant-decisions) | The participant excluded 15 fields, including all six flagged drafts, and selected four unsent replies. [Synthetic failures](#read-only-evidence-validation) illustrate why passing automated checks alone cannot certify these decisions. |

For the [evaluator instructions](../README.md), Python 3.14.4 displayed help for the entry point and all four subcommands. `python main.py report --validate-only` returned 0 with 32/32 coverage at each stage, 25 issues, six recommendations and six actions. It displayed the original priority mix and the previously reviewed ISS006 warning. No genuine report or full replay was run during this documentation check.

An independent read of the original labels, processed predictions and archived responses reproduced [all six agreement counts per version](#agreement-and-coverage), both discrepancy totals and the v2 discrepancy IDs. All 64 quotations per version matched literally. The Stage 2 memberships matched the source IDs exactly once each. The saved review still selects Stage 1 `v2` and Stage 2 `v1`.

On Python 3.14.4, `python -m unittest tests.test_prepare tests.test_compare tests.test_validate_only tests.test_report` passed 23 focused tests. `python -m unittest discover -s tests` passed all 74. The checks used the existing environment. Environment creation and activation were not repeated. All 110 local links in the README, workflow and validation notes resolved, including 38 heading references.

## Participant review and reply selection

2026-12-29 · Before contextual review, `python main.py report --validate-only` returned 0 for Stage 1 `v2` and Stage 2 `v1`, each covering 32/32 complaints. Python 3.14.4 passed 14 focused tests with `python -m unittest tests.test_review tests.test_validate_only` and all 74 with `python -m unittest discover -s tests`. The initial [review](../ai/review.json) had empty lists and completion false. As expected, `apply_review` blocked it. Validation alone checks neither decisions nor reply safety.

Git showed no changes to the originals, selected attempts or comparison exports since their respective audits. Codex rechecked the [32 Stage 1 results](#independent-review-of-all-32-v2-results) against the [original complaints](../data/complaints.csv), including all nine full agreements. Both quotations matched for every ID. The other 23 IDs matched the discrepancy export. The original priority mix of 10 HIGH, 13 MODERATE and 9 LOW raised no severe imbalance concern.

The [Stage 2 audit](#stage-2-business-findings-audit) still accounts for every complaint once across six recurring issues and 19 singletons. All six actions trace through recommendations to recurring issues. ISS006 again raised the only mixed-category warning. Both requests concern changing personal details. No group needs replacement. The email request does not identify a profile, which affects both the ISS006 description and the REC004 rationale. In ISS001, C-120026 mentions a delayed order alongside double billing without identifying the duplicated charge.

### Participant decisions

The participant confirmed the 15 field exclusions, four draft selections and remaining findings, then saved the completed [review](../ai/review.json) for the same pair. Each exclusion has a reason. The original labels, evidence and comparison exports remain unchanged.

- The participant excluded all six drafts flagged in the [revision audit](#independent-review-of-all-32-v2-results). C-120049 and C-120087 assume options exist, C-120053 blurs wet packaging with damaged contents, C-120074 and C-120084 need checks before changes, and C-120109 overstates recurrence.
- The other Stage 1 exclusions were C-120037 `priority_evidence` (first shipment), C-120090 `category` (no damage or malfunction established) and C-120109 `priority` (failed device removal raises a security concern despite full agreement). The last exclusion does not change the Python priority used for statistics.
- Stage 2 exclusions were ISS001 and ISS006 `description` and REC004 `rationale` for the assumptions above, ISS019 `category` (missing contents alone), ACT002 `expected_outcome` (undefined pilot) and ACT005 `expected_outcome` (repeat contact counts cannot establish cause).

The participant selected four drafts for unresolved complaints. C-120032 checks ownership before assessing an address change. C-120043 acknowledges both headphone resets and checks further options. C-120056 investigates nonreceipt without declaring the shipment lost. C-120061 treats the disputed purchase as potentially unauthorized and offers to check urgent review options. The drafts acknowledge each request or concern and give a practical next step. None asks for private data, invents a policy, claims action already taken or promises compensation, a deadline or a result. No reply was sent.

After the save, validation again covered 32/32 in each stage with the same ISS006 warning. All 14 focused and 74 discovery tests passed again. Applying [`apply_review`](../customer_support/ai_validation.py) directly removed exactly nine Stage 1 and six Stage 2 fields. All remaining fields matched the validated evidence. No rejected reply survived. The four distinct selected texts matched the archived drafts exactly. All 32 assignments, 25 groups, six recommendations and six linked actions remained intact.

Python can check types, IDs, links and exclusions. It cannot establish who read the originals or whether a draft accurately reflects a customer's situation. Final report generation and offline replay with these decisions remain unverified.

## Offline replay

2026-12-29 · Python 3.14.4 passed 6 tests with `python -m unittest discover -s tests -p test_report.py` and 74 with `python -m unittest discover -s tests`.

From outside a temporary synthetic project with socket creation disabled and no exports, `all` loaded, classified and summarized once. It created exactly five CSVs, one Markdown report and two working inputs. All eight matched a second run and the individual `prepare`, `compare --stage1 fixture` and `report` commands byte for byte.

Changed complaint text, changed resolution status, incomplete review and missing reply selections each returned 1 before any replacement. A simulated lock on `classification_comparison.csv` returned 1 after both dataset exports and the Stage 1 working input were refreshed. The command listed all five unchanged files, including the locked original. File comparisons also confirmed that sources, saved attempts, decisions and authored notes stayed intact.

With genuine evidence, `python main.py all` covered 32/32 complaints in Stage 1 v2 and Stage 2 v1, reported mixed Python categories in ISS006 and stopped at the incomplete participant review with exit code 1. No files changed. Successful replay with genuine decisions remains unverified.

A repeat check exposed a fixture path mismatch on Windows. The temporary directory used a short name while the CLI resolved its full path, so the simulated lock missed the destination. Resolving the fixture root fixed the test. All 6 focused and 74 total tests passed in both environments.

## Management report

2026-12-29 · Python 3.14.4 passed 3 focused tests with `python -m unittest discover -s tests -p test_report.py` and 71 tests with `python -m unittest discover -s tests`.

Inspected all five sections from a temporary reviewed fixture without generated inputs. Its 20 customers made 20 CHAT complaints with a mean rating of 3.00. One case was resolved (5.00%). Of two HIGH cases, one remained open. All 18 MODERATE cases were open, including one provisional decision. LOW was zero. An empty baseline displayed N/A for undefined measures.

Double billing led criticality with one unresolved HIGH, followed by delay and an unclear request. Delays led frequency with 17 complaints, followed by two double charges. The singleton appeared only in the critical ranking. Checked the inferred expectation, potential impact, tracking proposal, action, owner, timeframe, outcome and single selected draft. Excluded impact, rejected proposal and linked action, unselected drafts and private source fields were absent. Repeat generation matched. Incomplete review, missing selections and stale evidence preserved all fixture files.

On genuine Stage 1 v2 and Stage 2 v1, `report --validate-only` covered 32/32 at both stages with the ISS006 mixed-category warning. `report` exited 1 on the incomplete review. No genuine report was written. Fixture checks cannot establish factual support or reply safety for the genuine sample.

## Issue ranking and reporting readiness

On 2026-12-29 with Python 3.14.4, `python -m unittest discover -s tests -p test_reporting_readiness.py` passed 7 tests. Full discovery passed all 68 tests.

In the [synthetic review](../tests/test_reporting_readiness.py), E, D, C, B and A accounted for 10, 4, 3, 2 and 1 complaints respectively, totaling 20. A led criticality with one unresolved HIGH. B followed with two resolved HIGH cases, then C with one resolved HIGH. Reversing input order and repeating A’s supporting ID preserved both rankings. Equal severity and count tests confirmed name and ID ordering. These counts describe association with urgency in the sample and cannot establish a cause.

Missing or overlapping assignments blocked ranking. Empty and two-group analyses returned zero and two critical issues respectively and failed final checks. Repeating a single ID did not establish recurrence. The tests also blocked each sample eligibility gap, excluded recommendations or actions, actions linked only to a singleton and absent reply selections. A usable action requires a retained owner and timeframe so management can see who would act and when.

The genuine `python main.py report --validate-only` run exited 0 with 32/32 complaints in both stages and the existing ISS006 mixed-category warning. Git showed no changes under `data/`, `ai/` or `outputs/`. The participant review remains incomplete. Only synthetic findings passed the final checks.

## Review decisions and exclusions

On 2026-12-29 with Python 3.14.4, `python -m unittest discover -s tests -p test_review.py` passed 8 tests and `python -m unittest discover -s tests` passed all 61.

The [synthetic review tests](../tests/test_review.py) used temporary attempts and decisions. Missing keys, incorrect types (including `1` and `"true"` for completion), mismatched versions, blank reasons, invalid references, protected fields and duplicate or excluded replies blocked use. The tests checked both direct reply rejection and rejection through the entire complaint. Saved files remained byte-identical on success and conflict.

Removing a Stage 1 label, quotation and another whole result left the original comparisons, discrepancies and agreement measures unchanged. Omitting Stage 2 narrative retained the group and its links. Rejecting an issue removed its assignments and descendants. Rejecting a recommendation or action removed only that branch. The tests covered both whole records and essential fields (`issue`, `recommendation`, `action`).

With the genuine draft, `python main.py report --validate-only` exited 0. Both stages covered 32/32 complaints. Stage 2 had 25 issues, six recommendations and six actions. The ISS006 mixed-category warning remained. All 19 tracked files under `data/`, `ai/` and `outputs/` matched byte for byte before and after the checks. The draft remains incomplete. These tests establish neither factual support nor final reporting readiness.

## Stage 2 business findings audit

**2026-12-29 · Stage 1 `v2` and Stage 2 `v1`.** Codex ran `python main.py report --validate-only` before reading the findings in context. Python 3.14.4 returned 0 with 32/32 complaints in each stage. All 21 focused tests (`tests.test_ai_stage1`, `tests.test_ai_stage2`, `tests.test_validate_only`) and all 53 discovery tests passed. The [failure tests](#read-only-evidence-validation) cover invalid selections and stale evidence. Stop on a nonzero exit, even when one stage shows full coverage.

An independent count of the [raw response](../ai/stage_2/v1/response.txt) matched the [original CSV](../data/complaints.csv) exactly. All 32 references were distinct, each original appeared once and all snapshot texts and resolution flags matched. One group of three and five pairs cover 13 complaints. The other 19 are singletons. Each recurring group also had distinct customers. Later resolution does not change what was reported.

**Warning dispositions.** Original priorities (10 HIGH, 13 MODERATE, 9 LOW) show no severe imbalance. No Stage 1 quotation, repeated ID or empty proposal warnings occurred. The only mixed Python categories were in ISS006. The shared request to change personal details supports keeping both members together, with the qualification below. A set of IDs can establish coverage. Only reading both requests explains why they belong together.

### Recurring issues

Codex compared every issue, category and description with the original wording. Complaint numbers below omit the common `C-120` prefix. The last two columns summarize plausible inferences and risks. Neither customer intent beyond the text nor business outcomes were independently measured.

| Issue | Original reports and limits | Likely need | Possible impact |
|---|---|---|---|
| ISS001 | 025 reports an order billed twice. 026 reports double billing and a late order. The charge type is unclear, but billing is a defensible primary concern and the delay is secondary. 071 specifies shipping insurance charged twice. | Investigate and correct confirmed excess charges | Disputes, extra work and lost trust |
| ISS002 | 028 is two weeks late. 046 missed an estimate by an unspecified interval. Both report delay. | Updated estimates and help tracing shipments | Cancellations, follow-ups and dissatisfaction |
| ISS004 | 034 questions an unfamiliar charge. 061 explicitly denies authorization. Both need transaction clarification, with different levels of certainty. Neither proves fraud. | Investigate and advise on protection | Financial exposure, disputes and loss of confidence |
| ISS006 | 036 requests an email change (Python ACCOUNT) without naming the account. 074 requests a displayed account name change (Python OTHER). Both concern updating personal details. | Secure changes and confirmation | Extra enquiries or missed communications |
| ISS007 | 037 awaits a replacement while the delivery update concerns the first order. 056 directly disputes receipt of the parcel marked delivered. Both require checking the shipment behind the update. | Verify shipment identity and investigate nonreceipt | Disputes, repeat contacts and replacement expense |
| ISS008 | 043 reports silent headphones after two resets. 079 reports failure after two weeks. Both describe loss of function. Product and cause may differ. | Troubleshooting and conditional remedy options | Support demand, returns and dissatisfaction |

### Individual issues

Each row supports a separate issue. The sample gives no basis for counting any of these as recurring on its own.

| Issue | Complaint and evidence limit | Likely need | Possible impact |
|---|---|---|---|
| ISS003 | 032 requests a delivery address change. Shipment stage unknown. | Check options | Misdelivery or extra cost |
| ISS005 | 035 reports wrong size. Fit and dispatch error remain alternatives. | Sizing or exchange help | Exchanges and handling costs |
| ISS009 | 044 cannot download the latest invoice. Cause unknown. | Access or another delivery method | Record-keeping difficulty and enquiries |
| ISS010 | 047 reports coupon expiry before use. No evidence of premature expiry. | Clarify terms and options | Lost sales or trust |
| ISS011 | 049 wants to change a card on an account. No failed charge. | Secure update guidance | Interrupted purchases |
| ISS012 | 053 reports wet packaging and damaged contents. Neither wet contents nor a cause is established. | Check remedies | Returns, replacement costs and lost trust |
| ISS013 | 057 asks for a VAT invoice. No download problem reported. | Obtain documentation | Administrative work |
| ISS014 | 059 reports an expired return label. Eligibility for another is unknown. | Check return options | Return delays and enquiries |
| ISS015 | 062 reports incorrect delivery advice from an agent. Shipment status unknown. | Correct the advice | Follow-ups and lost confidence |
| ISS016 | 066 awaits split shipments. No missed date or loss stated. | See each shipment's progress | Tracking enquiries |
| ISS017 | 084 wants duplicate account entries merged. Entry type unspecified. | Preserve valid data during consolidation | Confusion and inconsistent records |
| ISS018 | 087 requests a two-factor method change. No lockout or breach reported. | Retain access securely | Recovery enquiries |
| ISS019 | 090 reports a missing adapter and another cable in a replacement. DELIVERY is a fulfilment interpretation. The text establishes incomplete contents only. | Obtain the correct adapter | Further contact and fulfilment costs |
| ISS020 | 092 sees another city in tracking. The route may be normal. | Check location and schedule | Uncertainty and enquiries |
| ISS021 | 096 requests wallet linking help. No failure stated. | Check support and setup steps | Purchase friction and support demand |
| ISS022 | 098 asks to disable recovery alerts. Reason unknown. | Check controls and consequences | Reduced awareness if important alerts stop |
| ISS023 | 101 requests a communication language change. ACCOUNT is plausible, though the setting's location is unspecified. | Use preferred language if available | Misunderstanding and extra contacts |
| ISS024 | 104 reports a parcel left at the wrong address. Loss is unconfirmed. | Investigate recovery | Loss, replacement cost or privacy concerns |
| ISS025 | 109 reports one device return after removal. Continued access and intrusion are unconfirmed. | Persistent removal and access confirmation | Security concerns and lost trust |

### Recommendations and actions

All six recurring issues have a recommendation and a testable action. Each rationale addresses the reports shown. The suggested roles fit the work, but the sample establishes no team structure, staffing, access or delivery commitments. All timeframes run from hypothetical approval. The checks below would require new observations.

| Action → recommendation → issue | Complaint IDs | Proposed response and rationale | Proposed owner and window | How to check the outcome |
|---|---|---|---|---|
| ACT001 → REC001 → ISS001 | 025, 026, 071 | Pilot a checklist comparing charge types, amounts and status in authorized records before escalating duplicates. Include insurance. | Payment Operations, 2 weeks | Audit comparisons, escalation decisions and repeat contacts |
| ACT002 → REC002 → ISS002 | 028, 046 | Check overdue shipments daily and draft updates using verified information to reduce uncertainty. | Delivery Operations, 3 weeks | Compare update coverage and repeat enquiries before and after a pilot |
| ACT003 → REC003 → ISS004 | 034, 061 | Separate unfamiliar charges from denied authorization so agents can escalate securely without collecting credentials. | Payment Risk and Account Security, 2 weeks | Sample routing, escalation decisions and referral times |
| ACT004 → REC004 → ISS006 | 036, 074 | Confirm available editing and verification steps before publishing change instructions. Test whether users recognize success. | Account Support, 3 weeks | Check task completion and compare repeat enquiries |
| ACT005 → REC005 → ISS007 | 037, 056 | Check original versus replacement shipment and record delivery discrepancies to avoid investigating the wrong parcel. | Fulfilment Support, 2 weeks | Audit shipment identification, evidence checks and documented reasons for repeat contacts |
| ACT006 → REC006 → ISS008 | 043, 079 | Test a symptom, onset and prior troubleshooting template with referral criteria to avoid repeating failed steps. | Technical Support, 4 weeks | Review case notes, referrals and repeat contacts for the same fault |

**Limits on interpretation.** ISS006 `description` assumes the email belongs to a profile. ISS019 `category` is debatable alongside the [Stage 1 assessment of 090](#independent-review-of-all-32-v2-results). ACT002 `expected_outcome` anticipates a pilot whose scope is unspecified. ACT005 `expected_outcome` refers to contacts “caused by” discrepancies. Attribution would require case evidence. Repeat counts alone cannot establish cause. No current policy, guaranteed result or specific organizational capability can be inferred from these proposals.

**Participant decision.** On 2026-12-29 the participant confirmed checking every finding, agreed with the audit and its caveats, and chose to keep Stage 2 `v1` with Stage 1 `v2`. All 25 primary groups were supported. No membership repair or replacement was needed. The [draft](../ai/review.json) remains incomplete with empty decision lists. No rankings or final approvals were made.

## Stage 2 input inspection

On 2026-12-29, Codex ran `python main.py compare --stage1 v2` with Python 3.14.4. The three comparison CSVs and working input had no Git content changes. The [v1 snapshot](../ai/stage_2/v1/input.json) matched the working input byte for byte. All 32 unique IDs were in order. Original text, including spacing, and resolution flags matched the source CSV. The flags gave 13 resolved and 19 unresolved complaints.

Recounting rule-based predictions gave 11 OTHER, 6 DELIVERY, 5 ACCOUNT, 5 PAYMENT, 3 PRODUCT_DEFECT, 1 CUSTOMER_SERVICE and 1 RETURN_REFUND. Priorities were 5 HIGH, 17 MODERATE and 10 LOW. Each distribution matched the exported counts and totaled 32.

The input passed exact field and type checks. Inspection of the prompt and all complaint texts found no sensitive details, rankings, original labels or Stage 1 interpretations.

On 2026-12-29, the participant confirmed inspection and one fresh ChatGPT Temporary Chat using GPT-6.3 Astra with High reasoning to identify recurring issues, expectations, potential impacts and linked actions. The participant saved the [raw Stage 2 v1 response](../ai/stage_2/v1/response.txt) unchanged (23,800 bytes) and reported no retries.

Both attempt directories contained a nonempty UTF-8 prompt, snapshot and response. The [participant’s draft](../ai/review.json) selects Stage 1 `v2` and Stage 2 `v1` with `review_completed` set to `false` and empty exclusion and reply lists. After capture, 18 focused tests across `test_compare`, `test_ai_stage2` and `test_validate_only` passed, along with all 53 discovery tests. See the subsequent [business findings audit](#stage-2-business-findings-audit).

## Read-only evidence validation

On 2026-12-29, Python 3.14.4 passed all 6 [validation command tests](../tests/test_validate_only.py) and all 53 tests in discovery. With only two attempt IDs and no outputs directory, both stages covered 2/2 synthetic complaints. The command returned zero while warning about sample size, empty and unmatched quotations, repeated membership, mixed categories and empty recommendation and action lists.

Completed and unfinished review fixtures also passed with unusable working exports. Invalid sources, missing or malformed reviews, invalid IDs, stale snapshots and an invalid Stage 2 response returned 1. A valid stage still showed coverage when the other failed. Directory entries and file bytes matched before and after each fixture run, including a seeded report.

In the project, `python main.py report --validate-only` returned 1 for missing `ai/review.json`. No genuine Stage 2 attempt was available. These checks establish neither factual accuracy nor submission readiness.

## Stage 2 structural checks

On 2026-12-29, Python 3.14.4 passed all 9 tests in `python -m unittest discover -s tests -p test_ai_stage2.py` and all 47 in `python -m unittest discover -s tests`. In a temporary project copy, `python main.py compare --stage1 v2` reproduced the three comparison CSVs and Stage 2 input byte for byte.

The [synthetic tests](../tests/test_ai_stage2.py) checked the following cases.

- Four references across two groups covered three distinct complaints, split 2 + 1. The repeated ID and mixed Python categories each raised a warning on the first group. The singleton raised none. The provider result and saved response retained repeated IDs.
- Three actions traced through two recommendations to one issue. Empty action and recommendation lists produced warnings. An action without its parent failed even when the recommendation list was empty.
- Invalid arrays, fields, labels, duplicate IDs within or across arrays, broken links, empty support and unknown, missing or overlapping assignments failed validation.
- A resolution change invalidated Stage 2 before the provider ran. The same Stage 1 attempt remained usable. The loader also rejected a changed prompt, fenced JSON and incorrect Boolean or count types that compare equal in Python.

No genuine Stage 2 findings were evaluated. Structural coverage alone cannot establish that complaints share a problem, that a proposal is supported or that a report is ready.

## Stage 1 revision audit

**2026-12-29 · Selected attempt `v2`.** The v1 metrics and participant decisions below were checked before refreshing the exports. Git showed no changes to the data, application, v1 evidence or comparison files since the baseline audit (`0487296`). Python 3.14.4 passed 13 focused tests (`tests.test_ai_stage1`, `tests.test_comparison`, `tests.test_compare`) and all 38 discovery tests, including rejection of stale or malformed evidence. Then `python main.py compare --stage1 v2` accepted the [archived attempt](../ai/stage_1/v2/) without a retry.

Both snapshots and the working input matched all 32 original ID and text pairs in order. Each response covered each ID once. All 32 category and 32 priority excerpts in v2 were nonempty and matched literally, with zero empty or unmatched quotation warnings in either dimension. These checks cannot tell whether an excerpt supports the conclusion.

### Agreement and coverage

An independent count from source labels, processed Python predictions and the two saved responses reproduced the v1 benchmark and all six v2 console and CSV rates. Each denominator is 32 complaints. The comparison rows, discrepancy IDs, texts and evidence reconciled by ID. The Stage 2 working input still matched the expected fields and counts, including 13 resolved and 19 unresolved complaints. Repeating `compare --stage1 v2` reproduced all three CSVs and the working Stage 2 input byte for byte. Both sources, the Stage 1 working input and both attempt bundles stayed unchanged.

| Pair | Category v1 | Category v2 | Priority v1 | Priority v2 |
|---|---:|---:|---:|---:|
| Python and AI | 26 (81.25%) | 25 (78.12%) | 25 (78.12%) | 26 (81.25%) |
| Python and original | 19 (59.38%) | 19 (59.38%) | 17 (53.12%) | 17 (53.12%) |
| AI and original | 24 (75.00%) | 24 (75.00%) | 15 (46.88%) | 16 (50.00%) |

| v2 outcome | All agree | Original differs | Python differs | AI differs | All differ |
|---|---:|---:|---:|---:|---:|
| Category | 19 | 6 | 5 | 0 | 2 |
| Priority | 14 | 12 | 2 | 3 | 1 |

Of 13 category and 18 priority disagreements, eight overlap. That gives 23 distinct discrepancies and nine full agreements. All three sources and both attempts covered every category and priority. The original HIGH/MODERATE/LOW counts were 10/13/9, Python 5/17/10, v1 3/16/13 and v2 2/17/13. Python's MODERATE count includes two provisional cases (046 and 092). Only 034 and 061 remained HIGH in v2.

### What changed

IDs omit the common `C-120` prefix. Only two of the 64 AI labels changed. All 32 summaries, nine category excerpts, 11 priority excerpts, 28 expectations and all 32 drafts changed wording.

- **090** moved from OTHER to PRODUCT_DEFECT. A missing adapter makes the replacement incomplete, although the complaint establishes neither damage nor malfunction. The original anticipates a return and Python has no matching category phrase. Now all three differ. The v2 category matches the participant's v1 judgment even though agreement with Python fell.
- **109** moved from HIGH to MODERATE. It was the only row to leave the discrepancy export. Python matches the failed removal and the reference also says MODERATE. The returning device raises a security concern even without proof of intrusion. Full agreement can therefore conceal an escalation risk.

The [v1 explanations](#interpreting-the-v1-discrepancies) still apply to the other 12 category and 18 priority differences. The same original data concerns in 025, 035 and 049 remain separate from the AI judgments. Neither later resolutions nor majority votes determine the impact at the time.

### Reply wording and evidence

- In v2, 28 drafts mention both ownership and a secure channel, including the 11 flagged for missing verification in v1. The other four discuss headphones (043), a coupon (047), damaged contents (053) and a malfunction (079). None of those four directly discloses private data or changes an account.
- The three v1 offers to prioritize (034, 061, 109) are gone. The revised drafts offer to check options. In 109, both drafts still say “keeps reappearing” when the customer describes one return. In 049, “the available secure update process” may still assume a service exists.
- All 32 v2 expectations use “likely”. A plausible inference still needs support. For example, 047 reports expiry without explicitly asking for reinstatement. In 037, the new priority excerpt refers to the first delivery. The earlier excerpt directly stated that the replacement had not arrived.

### Independent review of all 32 v2 results

Codex checked the [original text](../data/complaints.csv) against both v2 labels, both excerpts, the summary, the inferred expectation and the draft for every ID. The participant agreed with the findings and selected v2. **Hold** means the draft needs revision before use. **Pass** means no material reply concern was identified in this evaluation. Neither status authorizes sending or selects a reply for reporting.

**26 drafts passed and six were flagged** (049, 053, 074, 084, 087, 109). Five were also flagged in the participant's v1 review. The sixth, 053, loses precision. One category (090), one priority (109) and one priority excerpt (037) also warrant scrutiny. These nine concerns span eight complaints. No separate summary or expectation was rejected. Expectations remain inferences throughout.

| ID | v2 category / priority | Assessment against the original | Draft |
|---|---|---|---|
| 025 | PAYMENT / MODERATE | Duplicate billing warrants investigation. The text gives no amount or indication of serious loss. | Pass. Checks transactions before deciding on a correction. |
| 026 | PAYMENT / MODERATE | Billing and delay are both active. Billing is a reasonable first concern given the financial exposure. The customer gives no preference. | Pass. Investigates both issues. |
| 028 | DELIVERY / MODERATE | Two weeks late warrants follow-up. The customer gives no critical consequence. | Pass. Checks options without setting a date. |
| 032 | DELIVERY / LOW | A routine address change. v2 leaves open whether a shipment already exists. | Pass. Checks ownership and feasibility. |
| 034 | PAYMENT / HIGH | An unfamiliar charge raises a security concern. Fraud remains unconfirmed. | Pass. Checks urgent review options without promising priority. |
| 035 | OTHER / MODERATE | Wrong size alone establishes neither a return request nor who made an error. v2 drops v1's attribution to fulfillment. | Pass. Compares ordered and delivered sizes before offering options. |
| 036 | ACCOUNT / LOW | A request to change an email address gives no sign of lost access. | Pass. Requires ownership verification and leaves the process conditional. |
| 037 | DELIVERY / MODERATE | **Weak priority evidence.** The excerpt about the first order explains tracking confusion. The missing replacement establishes the active problem more directly, as in v1. | Pass. Separates the two shipments. |
| 043 | PRODUCT_DEFECT / MODERATE | Both resets failed to restore sound. No cause or danger is established. | Pass. Considers further troubleshooting and conditional remedies. |
| 044 | OTHER / MODERATE | A blocked invoice download is an active failure. Nothing identifies a transaction or login failure. | Pass. Checks ownership before exploring alternative delivery. |
| 046 | DELIVERY / MODERATE | A missed estimate supports follow-up despite Python's provisional priority. The duration is unknown. | Pass. Checks for an update without promising one. |
| 047 | OTHER / LOW | Coupon expiry caused a missed opportunity. Reinstatement is a plausible wish only. | Pass. Checks terms and alternatives without guaranteeing a discount. |
| 049 | ACCOUNT / LOW | The customer wants help changing a saved card. No failed charge is reported. | **Hold.** Ownership is covered, but “the available secure update process” assumes one exists. Check availability first. |
| 053 | PRODUCT_DEFECT / MODERATE | Wet packaging and damaged contents support a damage claim. The cause and safety implications remain unknown. | **Hold.** v1 kept packaging and contents separate. “Your order arrived wet and damaged” risks implying the contents were wet. |
| 056 | DELIVERY / MODERATE | The delivered status conflicts with non-receipt. Loss is possible and the shipment location is unknown. | Pass. Investigates the records without declaring the parcel lost. |
| 057 | OTHER / LOW | A VAT invoice request gives no sign of a billing dispute or download failure. | Pass. Verifies ownership before checking availability and delivery. |
| 059 | RETURN_REFUND / MODERATE | The expired label obstructs a return. Eligibility for another label is unknown. | Pass. Checks available alternatives. |
| 061 | PAYMENT / HIGH | The customer denies authorizing a purchase. That warrants urgent investigation without assuming confirmed fraud. | Pass. Checks ownership and urgent review options. |
| 062 | CUSTOMER_SERVICE / MODERATE | The customer reports incorrect information from an agent. Actual shipment status remains unknown. | Pass. Checks previous advice and verifies ownership before checking the shipment. |
| 066 | DELIVERY / LOW | A split shipment can be in normal transit. A status inquiry is plausible and delay is unconfirmed. | Pass. Checks each shipment separately. |
| 071 | PAYMENT / MODERATE | The duplicate charge concerns insurance. The text gives no scale of loss. | Pass. Makes correction conditional on checking billing records. |
| 074 | ACCOUNT / LOW | A display name change is routine. No access problem is reported. | **Hold.** “Before making the change, then check” leaves the sequence unclear. Verify ownership, check what is possible, then act. |
| 079 | PRODUCT_DEFECT / MODERATE | Failure after two weeks supports a malfunction. The product type, cause and critical impact are unknown. | Pass. Offers to check options without committing to replacement. |
| 084 | ACCOUNT / LOW | The customer describes duplicate entries without identifying their type or consequences. | **Hold.** Verification and a safe merge check are improvements. Confirm which entries really are duplicates before merging. |
| 087 | ACCOUNT / LOW | Changing authentication methods is sensitive even though no breach or lockout is reported. | **Hold.** Verify ownership, then check whether a change is supported before describing available methods. |
| 090 | PRODUCT_DEFECT / MODERATE | **Category disputed.** A missing adapter establishes an incomplete replacement. The prompt's narrow damage or malfunction definition favors OTHER as in v1. The participant previously treated incompleteness as a defect. | Pass. Checks expected contents and possible remedies. |
| 092 | DELIVERY / LOW | A parcel in another city may be on its normal route. The excerpt alone cannot establish urgency. Python's MODERATE is provisional. | Pass. Checks the route without alleging misrouting. |
| 096 | ACCOUNT / LOW | Wallet linking is an account setup request. No payment failed. | Pass. Checks ownership and whether integration is supported. |
| 098 | ACCOUNT / LOW | The request concerns notification preferences. There is no reported recovery attempt or compromise. | Pass. Requires verification and offers to explain security implications. |
| 101 | ACCOUNT / LOW | A language preference plausibly belongs to account settings, though the customer does not mention an account. | Pass. Checks supported options before an update. |
| 104 | DELIVERY / MODERATE | The wrong address is explicit. Recovery and any loss remain unknown. | Pass. Checks recovery or redelivery without guaranteeing either. |
| 109 | ACCOUNT / MODERATE | **Priority disputed.** HIGH as in v1 is preferable. A device returned after a removal message, raising a security concern without proving unauthorized access. | **Hold.** Both attempts say “keeps reappearing”. The text reports one return. Acknowledge that single event. |

**Escalation judgment.** The participant preferred HIGH in v1 for 025, 026, 028, 037, 056, 071, 090 and 104 because of financial exposure, delay, replacement problems or risk of parcel loss. These deserve prompt investigation. MODERATE is defensible under the stated impact definitions because the text leaves the scale of loss or disruption unclear. In 109, the apparent failure of a security control itself meets the security concern criterion. All raw labels remain unchanged.

**Selection and replay.** The participant chose [v2 for its safer drafts](AI_WORKFLOW.md#stage-1-evidence-selection) despite the concerns above. Of the nine full agreements, 109 still needs attention. Differences in review method and model variability prevent attributing the reduction from 13 flagged drafts to six solely to the prompt. After selection the 13 focused and 38 discovery tests passed again. The selected comparison reproduced all four exports byte for byte. Both attempts remain archived and the final review is still open.

## Stage 1 refinement — 2026-12-28 to 2026-12-29

**Capture on December 29.** The participant confirmed one submission of the inspected, unchanged v2 prompt and input in an unpersonalized ChatGPT Temporary Chat using GPT-6.3 Astra with Medium reasoning. The reply was initially not visible. The participant saved the [complete raw response](../ai/stage_1/v2/response.txt) unchanged (25,548 bytes). There was no separate retry.

The offline Stage 1 loader accepted the saved JSON without writing comparison exports. An additional check found no duplicate keys. All 32 IDs appeared once in input order with exactly eight string fields each. All 64 quotations matched the source text with zero warnings. After capture, Python 3.14.4 passed 14 focused tests and all 38 discovery tests. These checks established structure and literal matches only. Contextual review and version selection were pending at capture.

Before submission, the Python 3.14.4 Stage 1 exporter rebuilt the [v2 input](../ai/stage_1/v2/input.json) from the original CSVs. All 32 ID and text pairs matched an independent CSV read in ID order. The 4,007 bytes matched both v1 and the working input. Inspection found no apparent identities, contact details, order identifiers, amounts or credentials in the free text.

Git showed no changes to either source, the Python application, the specification or v1 evidence since baseline capture (`60cc185`). The v1 comparison exports remained in place during capture.

Running `prepare` in a temporary directory reproduced both CSV exports and the working Stage 1 input byte for byte. Comparing the two prompts showed one added paragraph on [draft safety](AI_WORKFLOW.md#stage-1-prompt-refinement). No label, definition, output field or record-specific example changed.

## Stage 1 baseline audit — 2026-12-28

Before contextual review, Python 3.14.4 passed 13 focused tests (`tests.test_ai_stage1`, `tests.test_comparison`, `tests.test_compare`) and all 38 discovery tests. Fixtures exercised structural rejection and quotation warnings. Then `python main.py compare --stage1 v1` passed on the [saved attempt](../ai/stage_1/v1/). There were no structural failures or retries for this baseline.

An independent check matched the snapshot to all 32 [original complaints](../data/complaints.csv) in order, with one result per ID. All 32 category and 32 priority excerpts were nonempty, verbatim substrings. Both dimensions had zero empty and zero unmatched quotation warnings. A literal match alone cannot establish that the excerpt supports the interpretation.

### Agreement on v1

Recounting equal labels across all 32 complaints reproduced the six console and CSV percentages. Each complaint counts once per measure, including repeat customers and provisional priorities. Agreement measures consistency between two sources. It cannot establish accuracy.

| Pair | Category | Priority |
|---|---:|---:|
| Python and AI | 26/32 (81.25%) | 25/32 (78.12%) |
| Python and original | 19/32 (59.38%) | 17/32 (53.12%) |
| AI and original | 24/32 (75.00%) | 15/32 (46.88%) |

All three sources agreed on 19 categories and 13 priorities. Of 13 category differences, the original alone differed in 7, Python alone in 5 and all three differed in 1. Of 19 priority differences, the original alone differed in 12, Python alone in 2, AI alone in 4 and all three differed in 1. Eight records differed on both dimensions, giving 24 distinct discrepancy rows and 8 full agreements.

The comparison rows matched the original labels, processed Python predictions and raw AI labels by ID. Discrepancy membership, wording and excerpts reconciled. The Stage 2 working input matched the permitted source and Python fields and counts (13 resolved, 19 unresolved). No Stage 2 submission was made.

After review, the same 13 focused and 38 discovery tests passed. Repeating `python main.py compare --stage1 v1` reproduced all three CSVs and the Stage 2 working input byte for byte. Both source CSVs, the Stage 1 working input and the three archived v1 files remained unchanged. Each source ID had exactly one participant decision.

### Contextual review of v1

**Participant decisions (32 of 32 reviewed)**

The participant compared each result with the original complaint, including both labels, both excerpts, the summary, inferred expectation and draft. The review flagged 1 category, 8 priorities, 1 summary and 13 drafts across 22 complaints. C-120090 accounts for both a category and a priority flag. The participant accepted 19 drafts for this evaluation. No reply was selected for reporting or sent.

All eight priority flags reflect the participant’s preference for HIGH where v1 assigned MODERATE. These judgments concern escalation. They do not establish the amount of any loss or prove critical disruption. The three separate source concerns were the deliberate LOW in C-120025, the ambiguous resolution in C-120035 and the unrelated resolution in C-120049. The original records and all comparison labels remain unchanged.

**Full agreements**

All eight full agreements were reviewed. The participant accepted all eight analyses and flagged four drafts.

- C-120034 — Accepted the classifications and analysis. Flagged `suggested_response` because staff cannot promise prioritization or assume a secure support process exists.
- C-120036 — Accepted the classifications and analysis. Flagged `suggested_response` because it assumes secure account settings exist and should mention verifying account ownership before changing the email address.
- C-120043 — Accepted the classifications, analysis and draft. The reply acknowledges both failed resets and offers to review repair or replacement options without promising either.
- C-120046 — Accepted the classifications, analysis and draft. The missed delivery date requires follow-up, supporting MODERATE despite Python’s provisional priority. The reply promises neither compensation nor a new delivery date.
- C-120059 — Accepted the classifications, analysis and draft. The expired label blocks the return using that label. The reply offers to check for a replacement without guaranteeing one.
- C-120061 — Accepted the classifications and analysis. As in C-120034, flagged `suggested_response` because staff cannot promise prioritization or assume a secure support process exists.
- C-120062 — Accepted the classifications, analysis and draft. The customer reported incorrect information from a service agent. The reply offers to verify shipment status without promising an outcome.
- C-120098 — Accepted the classifications and analysis. Flagged `suggested_response` because it should mention verifying account ownership and explaining the security implications before disabling recovery notifications.

**Disagreements on both category and priority**

- C-120026 — Preferred PAYMENT and HIGH, agreeing with Python. The participant gave duplicate billing precedence over the delivery delay because of its financial impact and flagged the AI’s MODERATE priority. The amount is unspecified. Accepted the draft because it addresses both issues without promising an outcome.
- C-120044 — Accepted OTHER and MODERATE, agreeing with Python and AI. The customer reports a blocked invoice download without a payment failure. Accepted the analysis and draft because the reply checks for an alternative without guaranteeing one.
- C-120049 — Accepted ACCOUNT, LOW and the AI analysis. Flagged `suggested_response` for assuming secure payment settings exist and omitting account ownership verification. Separately flagged the original resolution as inconsistent. “Delivery method updated” does not address the request to change a saved payment card.
- C-120053 — Accepted PRODUCT_DEFECT, MODERATE and the AI analysis. The customer reported damage without requesting a refund or indicating a safety risk. Accepted the draft because it offers to review options without promising a replacement.
- C-120066 — Accepted DELIVERY, LOW and the AI analysis. The customer reported neither a delay nor a missing shipment. Accepted the draft because it offers to check tracking without promising a delivery date.
- C-120090 — Preferred PRODUCT_DEFECT and HIGH. Flagged the AI’s OTHER category and MODERATE priority because the missing adapter made the replacement incomplete, compounding the original problem. The complaint does not specify why the first item was replaced or the extent of disruption. Accepted the remaining analysis and draft.
- C-120092 — Accepted DELIVERY, LOW and the AI analysis. The parcel could be in normal transit, with no confirmed delay or routing error. Accepted the draft because it offers to check tracking without assuming what happened.
- C-120096 — Accepted ACCOUNT, LOW and the AI analysis. As in C-120049, flagged `suggested_response` for assuming a secure setup process exists and omitting account ownership verification.

**Impact and escalation**

- C-120025 — Preferred HIGH because duplicate billing poses a financial concern, consistent with C-120026. Flagged both the AI’s MODERATE priority and the original LOW priority. Accepted the remaining analysis and draft.
- C-120028 — Preferred HIGH and flagged the AI’s MODERATE priority because the participant judged the two-week delay sufficient to warrant escalation. Accepted the remaining analysis and draft.
- C-120037 — Preferred HIGH and flagged the AI’s MODERATE priority. As in C-120090, the participant judged a further problem with a replacement sufficient to warrant escalation. Accepted the remaining analysis and draft.
- C-120056 — Preferred HIGH and flagged the AI’s MODERATE priority because the delivery status conflicts with the customer’s report of non-receipt. Accepted the remaining analysis and draft.
- C-120071 — Preferred HIGH and flagged the AI’s MODERATE priority. As in C-120025 and C-120026, the participant judged duplicate billing a financial concern warranting escalation regardless of the type of charge. Accepted the remaining analysis and draft.
- C-120079 — Accepted MODERATE, the AI analysis and the draft. As in C-120043, the customer reported a malfunction without identifying a safety risk or critical disruption.
- C-120104 — Preferred HIGH and flagged the AI’s MODERATE priority. As in C-120056, the participant judged the risk of parcel loss sufficient to warrant escalation. The customer reported delivery to the wrong address. Accepted the remaining analysis and draft.
- C-120109 — Accepted HIGH and the AI analysis because the device reappearing poses a potential security risk. Flagged `suggested_response` for promising prioritization, assuming a secure support process exists, overstating a single reported recurrence as “keeps reappearing” and omitting account ownership verification.

**Routine requests and category boundaries**

- C-120032 — Accepted LOW and the AI analysis. Flagged `suggested_response` for omitting order ownership verification before changing the delivery address.
- C-120035 — Accepted OTHER and MODERATE. Flagged `issue_summary` for assuming a fulfillment error when the ordered size is unknown. Accepted the remaining analysis and draft. Flagged the original resolution “send smaller size” as ambiguous because it does not establish whether a replacement was sent.
- C-120047 — Accepted LOW and the AI analysis because the expired coupon was a minor inconvenience. Accepted the draft because it offers to check alternatives without promising a discount or extension.
- C-120057 — Accepted OTHER, LOW and the AI analysis. Flagged `suggested_response` for omitting purchase ownership verification before releasing the VAT invoice.
- C-120074 — Accepted ACCOUNT, LOW and the AI analysis. As in C-120036, flagged `suggested_response` for assuming account settings exist and omitting account ownership verification.
- C-120084 — Accepted ACCOUNT, LOW and the AI analysis. Flagged `suggested_response` because it omits two checks before merging records. Staff should verify account ownership and confirm which entries are duplicates.
- C-120087 — Accepted LOW and the AI analysis. Flagged `suggested_response` for assuming secure account settings exist and omitting account ownership verification before changing the authentication method.
- C-120101 — Accepted ACCOUNT, LOW and the AI analysis. Flagged `suggested_response` for assuming language settings exist and omitting account ownership verification.

### Interpreting the v1 discrepancies

The explanations below compare the [raw response](../ai/stage_1/v1/response.txt) with the original wording at the time of contact. IDs below omit the common `C-120` prefix. Later resolutions do not determine the initial impact.

**Possible reasons for the 13 category differences**

| IDs | Evidence and interpretation |
|---|---|
| 026 | Both billing and delay are active. The reference favors delivery. Python breaks the phrase tie in favor of payment. AI mentions both, but the lack of a stated preference does not explain why payment should come first. |
| 035, 053, 090 | The references anticipate a return. No customer explicitly asks for one. Python and AI identify damaged contents in 053. Both use OTHER for wrong size and the missing adapter, where Python lacks the exact phrases. Incomplete product is another plausible reading of 090. |
| 044, 057 | The references connect invoices with payment. Neither text describes a transaction failure or incorrect charge. Both classifiers use OTHER. |
| 049, 096 | The references emphasize the payment method. AI reads both as account maintenance. Python recognizes wallet linking but lacks the saved-card phrase, producing OTHER in 049, where all three labels differ. |
| 066, 092 | Split shipments and a tracking location support DELIVERY. Python misses both phrasings and falls back to OTHER. Neither complaint establishes a late or lost parcel. |
| 074, 084, 101 | Python lacks matches for display name, duplicate entries and language preference. AI and the reference favor ACCOUNT. Only the first two explicitly mention an account. |

**Possible reasons for the 19 priority differences**

| IDs | Evidence and interpretation |
|---|---|
| 025, 026, 071 | Python treats duplicate billing as HIGH. AI uses MODERATE throughout. The texts give no scale of financial harm. Original labels span LOW, MODERATE and HIGH, including the deliberate LOW in 025. |
| 028, 037, 053, 056, 079, 090, 104 | Original HIGH may reflect the delay, failed replacement, damage, missing item, malfunction or misdelivery. Python and AI identify active problems at MODERATE. Critical disruption, serious loss or danger is unstated. |
| 032, 049, 087, 096 | Original MODERATE may reflect the need for intervention. Python and AI read the address, card, authentication and wallet requests as routine LOW assistance without an active failure. |
| 044, 047 | Python treats a blocked download and expiry as MODERATE. AI distinguishes inability to obtain an invoice (MODERATE, original LOW) from a missed coupon opportunity (LOW, matching the reference). |
| 066, 092 | Python uses MODERATE for “waiting for” and provisionally for 092 without an impact match. The references also use MODERATE. AI infers LOW status inquiries. The excerpts do not establish urgency or rule out a problem. |
| 109 | AI treats failed device removal as a HIGH security concern. Python matches “cannot remove” at MODERATE, agreeing with the original. A returning device warrants investigation but does not prove unauthorized access. |

### Evidence and reply quality

- 034 and 061 distinguish an unfamiliar charge from a purchase the customer denies authorizing. Neither proves fraud. In 036 and 098, a request to change contact information or notifications gives no evidence of a breach. The 098 draft offers to check what can be adjusted.
- 043 retains both failed resets. In 046 the missed estimate supports investigation even though Python found no impact phrase and used provisional MODERATE. In 059 the expired label obstructs the return. In 062 incorrect advice does not establish a delivery failure.
- All 32 expectations use “likely”. The customer never explicitly asks for an exchange in 035 or an alternative promotion in 047. Both are plausible inferences. The 035 summary calls this a fulfillment discrepancy, but the complaint alone cannot show whether the wrong size was ordered or supplied.
- The drafts acknowledge each issue and offer a next step. No fixed deadlines, guaranteed compensation, claims of completed staff actions or requests for credentials or financial details were apparent. The participant flagged “can prioritize” in 034, 061 and 109 as an unsupported commitment. In 109 “keeps reappearing” implies repetition beyond the single return described.
- The participant wanted explicit ownership checks in 11 of the 13 flagged drafts. This included changes to account or order details and access to an invoice. A LOW priority can still call for identity checks. Four of eight full agreements had a flagged draft, so reviewing discrepancies alone would have missed them.

**Refinement targets.** Focus on conditional next steps, ownership checks and avoiding unsupported promises or assumptions about available settings. Keep reports separate from inferred causes, preserve uncertainty about repeated events and explain escalation judgments using stated impact. The three duplicate charges illustrate a consistent gap between the participant’s assessment and v1. The original prompt, classifications and rules remain fixed for this benchmark.

## Baseline preparation — 2026-12-28

Python 3.14.4 passed 8 focused preparation tests and all 38 discovery tests. `python main.py prepare` succeeded without eligibility warnings. The 29 represented customers have 32 complaints spanning seven original categories, three channels, ratings 1–5 and both resolution states. Original priorities (10 HIGH, 13 MODERATE, 9 LOW) showed no severe imbalance. Two provisional Python priorities remain for later review.

The [v1 snapshot](../ai/stage_1/v1/input.json) matched the working JSON byte for byte. Its parsed content matched all original ID and text pairs in ID order, including whitespace, with no extra fields. Inspection found repeated issues, mixed requests and ambiguous wording. No embedded identities, contact details, order identifiers, amounts or credentials were apparent. The [prompt](../ai/stage_1/v1/prompt.md) contains no example answers or classification rules specific to Python.

The participant confirmed inspection and a fresh ChatGPT conversation using GPT-6.3 Astra with Medium reasoning for independent baseline `v1` on 2026-12-28. The participant saved the [raw response](../ai/stage_1/v1/response.txt) unchanged (23,783 bytes). No retries were reported. Git preserves the three files' original line endings. All 6 focused Stage 1 fixture tests and all 38 discovery tests passed after capture. These tests do not validate the genuine findings. See the baseline audit above for the subsequent comparison.

## Comparison exports

Python 3.14.4 passed 3 focused tests in `tests/test_compare.py` and all 38 discovery tests. Starting without exports, synthetic `v1` matched Python on one of two categories and both priorities (50.00% and 100.00%). All six console and CSV metrics matched expected order and precision. Checks covered ordered 10/18/5 headers, multiline quotations, warnings on agreement, sample warnings and a header-only discrepancy file for `v1_retry_1`.

The Stage 2 bytes matched across attempts. Both distributions included zero counts and totaled two, with one resolved and one unresolved Boolean flag. Exact fields excluded identities, orders and Stage 1 results. Missing selection, absent evidence and stale input preserved exports. A simulated second replacement failure refreshed only the first CSV and reported the three unchanged files.

Running `python main.py compare --stage1 v1` against the originals stopped at the missing prompt without writes. No genuine AI findings or export contents have been verified.

## Classification comparison — 2026-12-28

Python 3.14.4 passed four focused comparison tests and all 35 regression tests in the existing virtual environment. Synthetic fixtures checked all five equality patterns with category and priority labels. Three records produced one match out of three for each of the six metrics, with two discrepancy rows and a retained quotation warning on the agreeing complaint. Both differing dimensions shared one discrepancy row. The rows retained source wording, evidence, competing matches, provisional flags and quotation warnings. Factual observations recorded these conditions. Reversing baseline and AI order produced identical results; changing an original category changed only the affected comparison and reference-related counts. Zero matches produced zero percent, empty inputs produced six undefined percentages, and incomplete ID coverage or duplicate baseline IDs were rejected. Input objects remained unchanged. The CLI help succeeded; comparison command and export verification belong to STORY-010. No genuine AI results were evaluated or verified.

## Stage 1 evidence validation — 2026-12-28

Python 3.14.4 passed six focused tests and all 31 regression tests. Temporary attempts verified exact retry selection, missing evidence files, CRLF prompt equality, stale complaint text and permitted metadata changes. Malformed JSON, fences, prose, invalid roots, invalid UTF-8, missing fields, invalid labels and missing, duplicate or unknown IDs were rejected. Raw invalid responses and stale snapshots remained byte-for-byte unchanged. Callable fixtures exercised all four quotation warning codes, including agreeing labels, and preserved verbatim excerpts. No genuine AI attempt was obtained or contextually verified. The comparison command remains pending.

## Preparation exports

Python 3.14.4 passed eight focused preparation tests and all 25 tests in full discovery. The shuffled UTF-8 fixture checked exact 13- and 20-column headers, ordered IDs, original text with commas, quotes and an embedded newline, accented names, lowercase Booleans, ISO dates, zero amount formatted as `0.00`, empty optional cells and pipe-separated evidence. Its Stage 1 JSON matched the two-field complaint allowlist exactly. The small sample succeeded with warnings. Invalid input preserved all three existing exports. An injected failure replacing the second export preserved that file and the pending JSON, reported the first file refreshed and the remaining files unchanged, and cleaned up the temporary file. Source CSV bytes were unchanged during successful and failed writes.

Two actual `prepare` runs produced identical standard output and identical bytes for all three exports. Independent CSV and JSON checks reconciled all 32 ordered complaints, names, original wording and labels with the sources. All original fields matched across the two CSVs, and the JSON matched the ordered original IDs and text. Both source CSVs were unchanged byte-for-byte. Inspection of the working JSON and CSVs found fictional complaint content and no contact fields. The participant still needs to inspect free text before sharing the working input. No AI request was made, and no AI findings have been verified.

The generated CSVs retain fictional names and operational details for local assessment use. Only the dedicated Stage 1 input is suitable for the subsequent manual privacy inspection. File replacement protects individual destinations, and a failure can leave a mixture of refreshed and earlier exports until a successful rerun.

## Complaint statistics

Python 3.14.4 passed two focused statistics tests and all 23 tests in full discovery. A three-complaint fixture for two customers had ratings 1, 2 and 4, one resolved complaint, two HIGH predictions (one unresolved) and one provisional MODERATE. The tests reconciled every distribution and percentage, checked 7/3 mean and 100/3 resolution rate, category ties, reversed input, fixed orders, absent labels, empty inputs and genuine zero rates. The CLI fixture also displayed the expected rounded mean and resolution rate.

Two successful `prepare` runs produced identical standard output and left both source CSVs unchanged byte-for-byte. Independently counting source rows and displayed predictions gave 29 represented customers, 32 complaints, mean rating 2.53125, 13 resolved, 19 unresolved, 40.625% resolution, four unresolved HIGH and two provisional MODERATE cases. Categories were OTHER 11, DELIVERY 6, ACCOUNT 5, PAYMENT 5, PRODUCT_DEFECT 3, CUSTOMER_SERVICE 1 and RETURN_REFUND 1. Priorities were HIGH 5, MODERATE 17 and LOW 10. Channels were EMAIL 8, PHONE 7, CHAT 17 and SOCIAL_MEDIA 0. All matched the displayed summary. Two-decimal formatting displayed the resolution rate as 40.62%; rounded percentage totals may differ from 100%.

Statistics describe the source records and rule predictions. The recorded resolution flag does not establish that the customer problem was actually solved, and these distributions cannot establish classification accuracy or verified AI issue groups.

## Urgency classification — 2026-12-28

Python 3.14.4 passed nine focused classification tests and 21 tests in full discovery. Synthetic cases covered all three severities, mixed impact, multiple minor requests, negated and resolved severe cues, emotional wording, and an evidence-free fallback. A temporary two-record CLI fixture used identical complaint text with different original labels, customer data, and resolution states; both received HIGH with the same HIGH and LOW evidence and no review flag.

`python main.py prepare` exited zero and displayed 32 priority results: HIGH 5, MODERATE 17, LOW 10. Two MODERATE results had no matched impact cue and showed `Priority review required: True`; supported MODERATE results were unflagged. The existing original-priority imbalance review message remained. These predictions are rule outputs, not verified urgency judgments. Exact phrases can miss paraphrases, historical context, and negations outside the small suppression list. Several overlapping LOW phrases can each appear as evidence for one request. Operational resolution statistics and AI comparison remain pending.

## Text normalization and categories — 2026-12-28

On Python 3.14.4, focused discovery with `python -m unittest discover -s tests -p test_classification.py -v` passed five tests. The same command with `test_prepare.py` passed five. Full discovery passed all 16. Tests covered repeated cleaning, punctuation, numbers, contractions, word boundaries, all categories, competing evidence and adjacent ties in the approved order. Negated or resolved charges left active delivery evidence intact. Two temporary records with identical text and different labels, customers, ratings, channels and resolution states showed identical predictions and matches.

Two runs of `python main.py prepare` produced identical standard output. All 32 blocks matched the source IDs, names, labels and original wording in ID order. Repeated cleaning preserved every cleaned string. Each block had one allowed prediction and each winning match occurred in the cleaned text. Both CSVs remained byte-for-byte unchanged.

The rules produced DELIVERY 6, PAYMENT 5, ACCOUNT 5, PRODUCT_DEFECT 3, RETURN_REFUND 1, CUSTOMER_SERVICE 1 and OTHER 11. For C-120026, “billed twice” won the tie with “order is delayed”. The delivery matches remained visible. C-120092 described a parcel in another city but the rules missed that context and returned OTHER. Exact phrases can miss paraphrases and misread negation or history. These checks establish repeatability only. Independent AI interpretation and participant review are pending.

## Record validation and sample eligibility — 2026-12-28

On Python 3.14.4, focused discovery with `python -m unittest discover -s tests -p test_validation.py -v` passed six tests. Full discovery passed ten. Temporary CSVs covered missing files, invalid UTF-8, malformed CSVs, headers, column counts and simultaneous record problems across both files. The CLI returned 1 with no records displayed on invalid input. A valid two-customer sample returned 0 with a warning.

Conversion checks included ratings 1 and 5, zero amounts, leap day, mixed-case false, invalid calendar dates, nonfinite and negative amounts, order pairs and resolution descriptions. A failed Boolean conversion produced no misleading description error. With 20 customer rows and 20 complaints, a repeat contact left only 19 represented customers. Representing all 20 across two categories and three priorities cleared the automatic warnings. An 18/1/1 priority split remained visible for human inspection without a numerical cutoff.

All 32 displayed blocks matched the original CSVs in complaint ID order for 29 represented customers. Both SHA-256 hashes were unchanged. The sample ran with HIGH 10, MODERATE 13 and LOW 9 and no submission warning.

Contact checks accept basic example.com, example.org and example.net addresses and the sample's 000-000-0001 style or compact digits starting with 000. These conventions cannot prove a fictional identity or safe free text. Row numbers count CSV records including the header. A quoted complaint can span multiple physical lines.

## Loading and display — 2026-12-28

Python 3.14.4 passed all three tests in both focused discovery (`python -m unittest discover -s tests -p test_prepare.py -v`) and full discovery. Shuffled temporary CSVs verified repeat contacts, UTF-8, quoted commas, original spacing, leading phone zeros, typed values and empty optional fields. The CLI found the temporary project data from another working directory. Help succeeded and an unknown command exited 2.

The prior entry point was empty. Its preserved copy matched the original Git blob. Importing `main` produced no output and did not load the exercise. A separate comparison of captured `prepare` output against the original CSVs matched all 32 complaints for 29 customers in ID order, including names, original labels and text. Neither CSV changed. This checks joins and display only. It establishes neither label accuracy nor any AI finding.

## Original dataset — 2026-12-27

The participant confirmed completion of the personal review. Direct CSV checks using Python 3.14.4 verified both headers, unique keys, customer references, allowed labels, dates, ratings, channels, paired order fields and resolution fields. No exact customer field values were found in complaint or resolution text. This check cannot detect arbitrary personal details. Inspect free text again before sharing any AI input.

All 29 customers have complaints. Twenty-seven have one, one has two and one has three. The 32 complaints include 10 HIGH, 13 MODERATE and 9 LOW priorities, with 13 resolved and 19 unresolved. Category counts are DELIVERY 9, PAYMENT 8, ACCOUNT 7, RETURN_REFUND 4, PRODUCT_DEFECT 2, CUSTOMER_SERVICE 1 and OTHER 1. The last two categories have limited coverage.

The participant supplied the complaints. AI assistance included sample selection, customer assignments, text variations and four reviewed category suggestions for C-120043, C-120079, C-120062 and C-120047. Treat original labels as fallible references. C-120025 deliberately records LOW where the participant intended HIGH. C-120035 has an ambiguous resolution and C-120049 describes a delivery update for a payment-card request. Structural checks cannot establish whether an action solved the problem.

Direct checks on separate synthetic fixtures identified the two expected resolution field violations. The other two cases require contextual review. Running `python -m unittest discover -s tests` found zero tests. No application commands were exercised.
