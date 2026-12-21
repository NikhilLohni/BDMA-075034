# BDMA Assignment 2 - Pharmaceutical Supply Chain Analytics
**Nikhil Lohni | 075034 | Section K | FORE School of Management**

## Objective
Two independent business decisions using a new real-world dataset (not the simulated pharmaceutical batch inventory from Assignment 1). BP01: which product/destination portfolios concentrate recorded commodity procurement value? BP02: which route/mode/country segments have a higher proportion of lines delivered after their scheduled date?

## Setup with MongoDB Compass / Atlas

Database: `pharma_supply_chain_nikhil`. Collections: `shipment_lines_raw` and `shipment_lines_clean`. Do not replace existing collections outside this assignment. No dashboards are included, as planned.

1. Read SOURCE.md for origin, scope and permission limitations. From the data folder run `python prepare_raw.py` (standard library only; you may instead download the CSV from the source link and supply a path). The script makes a JSON array of all 10,324 selected embedded records.
2. Optional independent source checks: `python verify_source.py SCMS_Delivery_History_Dataset.csv`. Expected results are saved under results/source_independent_validation.json.
3. In MongoDB Compass, create the database and raw collection in a fresh database if reproducing. Import shipment_lines_raw.json using Add Data > Import JSON. If using the existing Atlas database, skip import when count is already 10,324; do not reinsert IDs.
4. Open the raw collection's Aggregations tab, use text/pipeline mode and paste the full arrays in queries/V01_raw.json and V03_unique.json. A duplicate result returning no documents means zero duplicate groups.
5. Paste C01_clean.json in the raw collection's Aggregations tab and run it once. Its final $merge writes or replaces records by _id in shipment_lines_clean; it never changes shipment_lines_raw. Use an empty clean collection for a fresh reproduction. Running it again on the same 10,324 IDs is safe; always recheck the final count.
6. Open cleaned collection in Compass, run V02_clean, V03_unique, V04_reconcile and V05_dates. Run V06_reconcile_all from the RAW collection to independently recompute and compare every transformed field. The first stage of V04 uses a lookup to raw with matching _id; it checks identity, quantity and reported values. Counts and values match the independently calculated source results. V06 confirmed zero missing clean IDs, duplicate matches or transformed-field mismatches.
7. Run all BP01_* and BP02_* pipelines on the cleaned collection. BP01 shows line counts, pack counts and recorded value by groups. BP02 shows late counts, late percentage, positive delay mean and value associated with late lines. Use full country output for completeness, but only compare rates for countries with >=100 lines and known mode categories for mode comparison. See problems.md.
8. Compare query outputs with the observed files in results/ and the report. The result JSON files contain the actual Atlas response documents, not fabricated examples. The empty result for both V03 runs is expected. Do not commit connection strings or credentials. Course requirements: https://adityadua.com/BDMA/assignments.html

## Expected reconciliation and key insights
- 10,324 unique commodity lines in 43 countries, 189,265,090 packs (heterogeneous contents), USD 1,627,584,457.29 reported line value. 17 zero values retained.
- 1,186 late lines (11.49%), 2,814 early and 6,324 scheduled-day deliveries; all dates valid. Signed delays range -372 to +192 days. Investigate extremes, not automatic exclusions.
- BP01: ARV value USD 1,413,220,072.88 (86.83%); HRDT USD 213,344,761.81 (13.11%). Nigeria USD 350,272,104.87 and Zambia USD 246,988,840.41 are top country totals. Prioritise these portfolios for value review.
- BP02: RDC 927/5,404 late (17.15%), direct drop 259/4,920 (5.26%). Ocean 65/371 (17.52%), air 587/6,113 (9.60%). These are line rates, not unique shipment rates; review route and country mix before operational changes.
- All figures refer to observed historical commodity lines, not causality, current service or full landed cost.

## Contents
- SOURCE.md, data_dictionary.md, model.md, problems.md and cleaning_log.md.
- data/: retrieval and independent QA scripts (no full CSV distributed because mirror licence is unknown).
- queries/: strict JSON aggregation pipelines compatible with Compass.
- results/: observed MongoDB outputs and independent CSV cross-check.
- Standalone report PDF.

AI disclosure: ChatGPT assisted with dataset retrieval/preparation, MongoDB query design and execution, analysis verification, writing and packaging. Student should run and explain the queries before submission.
