# Data quality and cleaning log

**Student:** Nikhil Lohni (075034), Section K  
**Scope:** 10,324 historical SCMS pharmaceutical/health-commodity line items  
**Execution:** MongoDB Atlas, database pharma_supply_chain_nikhil, raw and clean collections; 22 December 2026 (IST).

| Check | Raw evidence | Clean evidence | Decision |
|---|---:|---:|---|
| Records | 10,324 | 10,324 | Retain all original source IDs. |
| Duplicate ID groups | 0 | 0 | No duplicates removed; PO/ASN numbers can repeat legitimately. |
| Missing required key fields | 0 | 0 | No imputation or exclusion. |
| Quantity stored as text | 10,324 | 0 | Convert to integer packs. |
| Date fields stored as text (rows) | 10,324 | 0 | Convert both scheduled and actual date to BSON Date at UTC midnight. |
| Invalid or non-positive quantities | 0 | 0 | No exclusions. |
| Invalid negative/missing commodity and pack prices | 0 | 0 | Convert to numeric; retain reported values. |
| Zero reported line value | 17 | 17 | Retain; zero is not automatically a missing value. |
| Shipment mode unavailable | 360 (N/A) | 360 (null) | Do not infer mode; separately label unknown. |
| Freight unavailable/non-numeric | 4,126 | 4,126 (null) | Preserve original strings in raw; exclude from numeric freight metrics. |
| Weight unavailable/non-numeric | 3,952 | 3,952 (null) | Preserve raw; no artificial zero filling. |
| Absolute price discrepancy over USD 0.01 | 598 | 598 | Capture commercial.priceVariance; do not overwrite reported commodity values. |
| Total recorded commodity value (USD) | 1,627,584,457.29 | 1,627,584,457.29 | Exact aggregate reconciliation to cents. |

## Post-cleaning reconciliation

- 10,324 valid date pairs: 2,814 early; 6,324 scheduled-day; 1,186 late. Delay range is -372 to +192 days. These unusually early/late lines remain in the dataset; no evidence they are erroneous.
- V04: 10,324 cleaned rows; 0 missing/nonunique raw matches; 0 reported value discrepancies; 0 quantity discrepancies.
- V06: 10,324 raw rows; 0 missing clean matches; 0 multiple clean matches; 0 transformed-field discrepancies after independently recomputing the transformation.
- Both V03 duplicate checks returned no documents, meaning zero duplicate groups.
- Atlas outputs agree with the independent CSV cross-check for total counts/value and all product-group, country, route and shipment-mode result groups.
- Source ID is the primary identifier. There are no foreign collections to validate; the raw-to-clean one-to-one relationship is explicitly checked.
- All records retained; no outlier deletion, synthetic replacements, or manual overwriting. Price variance is an audit flag, not proof of a billing error. Actual delivery may precede scheduled delivery.

Observed outputs: results/V01_raw.json, V02_clean.json, V03_unique_raw.json, V03_unique_clean.json, V04_reconcile.json, V05_dates.json, V06_reconcile_all.json. The cleaning operation's result (C01_clean.json) is empty because it writes to a destination collection; the following checks establish success.
