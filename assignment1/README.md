# BDMA Assignment 1 | Pharmaceutical Batch Inventory Management
**Nikhil Lohni | 075034 | Section K**

A fictional pharmaceutical distributor's single embedded batch inventory dataset. Synthetic November 2026 snapshot; one document per batch. MongoDB Atlas used for validation, cleaning and basic queries. No real medications or patient records.

## Repository structure
| Folder | Contents |
|---|---|
| 01_Data | Raw and cleaned JSON, source/generation notes, data dictionary |
| 02_Data_Model | Embedded model diagram and relationships |
| 03_Data_Validation | Pre-cleaning checks, actual outputs and evidence |
| 04_Data_Cleaning | Cleaning pipeline, execution receipt and log |
| 05_Post_Cleaning_Validation | Repeated checks, reconciliations and outputs |
| 06_MongoDB_Basic_Queries | Query examples and results |
| 07_Scripts | Seeded generator, optional query runner |
| 08_Report | One-page PDF |
| BRD.md | Scope, requirements and acceptance criteria |

## Reproduce in MongoDB Compass
1. Create a fresh database such as pharma_inventory_repro, collection batches_raw; import 01_Data/Raw_Data.json as JSON array.
2. Run 03_Data_Validation/Validation_Queries.json in the Aggregations text editor. Verify result against the saved outputs.
3. Review the cleaning log and confirm duplicate payloads. Run 04_Data_Cleaning/Cleaning_Queries.json against batches_raw; it writes batches_cleaned via $out. Use a fresh database; do not overwrite valuable data.
4. Run the post-cleaning Validation_Queries.json, Reconciliation_Query.json and Derived_Check_Query.json on batches_cleaned; run Removal_Query.json on batches_raw.
5. On batches_cleaned run 06_MongoDB_Basic_Queries/Queries.json. Each facet is a query example.
6. Cleaned_Data.json is an actual Atlas extraction, with date strings wrapped in Extended JSON date syntax for MongoDB import. The generator script runs with Node.js only, no external dependencies.

Synthetic records are not evidence of actual medicine shelf life, dispensing or business performance. Data may be shared for learning. AI assistance was used in preparation and documentation; review and reproduce before submission. No dashboards or credentials included.

## Verified outcome
200 raw; 192 cleaned. Five exact duplicate copies and three invalid negative quantities removed. Converted dates and eight quantity strings, corrected 7 category/5 status labels and six valid-quantity stock totals. Four unknown warehouse values retained. All remaining validation checks passed. The synthetic inventory has 18,510 packs across 192 batches. 17 expired lots hold 1,785 packs; six nonexpired lots with stock fall within 0–30 days of the snapshot.
