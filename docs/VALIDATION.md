# Validation

## Loading and display — 2026-12-28

Python 3.14.4 passed all three tests in both focused discovery (`python -m unittest discover -s tests -p test_prepare.py -v`) and full discovery. Shuffled temporary CSVs verified repeat contacts, UTF-8, quoted commas, original spacing, leading phone zeros, typed values and empty optional fields. The CLI found the temporary project data from another working directory. Help succeeded and an unknown command exited 2.

The prior entry point was empty. Its preserved copy matched the original Git blob. Importing `main` produced no output and did not load the exercise. A separate comparison of captured `prepare` output against the original CSVs matched all 32 complaints for 29 customers in ID order, including names, original labels and text. Neither CSV changed. This checks joins and display only. It establishes neither label accuracy nor any AI finding.

## Original dataset — 2026-12-27

The participant confirmed completion of the personal review. Direct CSV checks using Python 3.14.4 verified both headers, unique keys, customer references, allowed labels, dates, ratings, channels, paired order fields and resolution fields. No exact customer field values were found in complaint or resolution text. This check cannot detect arbitrary personal details. Inspect free text again before sharing any AI input.

All 29 customers have complaints. Twenty-seven have one, one has two and one has three. The 32 complaints include 10 HIGH, 13 MODERATE and 9 LOW priorities, with 13 resolved and 19 unresolved. Category counts are DELIVERY 9, PAYMENT 8, ACCOUNT 7, RETURN_REFUND 4, PRODUCT_DEFECT 2, CUSTOMER_SERVICE 1 and OTHER 1. The last two categories have limited coverage.

The participant supplied the complaints. AI assistance included sample selection, customer assignments, text variations and four reviewed category suggestions for C-120043, C-120079, C-120062 and C-120047. Treat original labels as fallible references. C-120025 deliberately records LOW where the participant intended HIGH. C-120035 has an ambiguous resolution and C-120049 describes a delivery update for a payment-card request. Structural checks cannot establish whether an action solved the problem.

Direct checks on separate synthetic fixtures identified the two expected resolution field violations. The other two cases require contextual review. Running `python -m unittest discover -s tests` found zero tests. No application commands were exercised.
