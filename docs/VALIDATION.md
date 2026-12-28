# Validation

## Baseline preparation — 2026-12-28

Python 3.14.4 passed 8 focused preparation tests and all 38 discovery tests. `python main.py prepare` succeeded without eligibility warnings. The 29 represented customers have 32 complaints spanning seven original categories, three channels, ratings 1–5 and both resolution states. Original priorities (10 HIGH, 13 MODERATE, 9 LOW) showed no severe imbalance. Two provisional Python priorities remain for later review.

The [v1 snapshot](../ai/stage_1/v1/input.json) matched the working JSON byte for byte. Its parsed content matched all original ID and text pairs in ID order, including whitespace, with no extra fields. Inspection found repeated issues, mixed requests and ambiguous wording. No embedded identities, contact details, order identifiers, amounts or credentials were apparent. The [prompt](../ai/stage_1/v1/prompt.md) contains no example answers or classification rules specific to Python.

The participant confirmed inspection and a fresh ChatGPT conversation using GPT-6.3 Astra with Medium reasoning for independent baseline `v1` on 2026-12-28. The participant saved the [raw response](../ai/stage_1/v1/response.txt) unchanged (23,783 bytes). No retries were reported. Git preserves the three files' original line endings. All 6 focused Stage 1 fixture tests and all 38 discovery tests passed after capture. These tests do not validate the genuine findings. Comparison and contextual checks remain pending.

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
