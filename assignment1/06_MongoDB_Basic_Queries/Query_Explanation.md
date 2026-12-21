# Basic MongoDB query evidence
Run Queries.json on batches_cleaned. Actual complete aggregation output is Outputs.json.

| Query | Purpose | Result |
|---|---|---|
| Q01_total | Count batches, sum packs and cost proxy | 192; 18,510 packs; INR 893,800 |
| Q02_status | Group by status | 159 available, 17 expired, 16 out of stock |
| Q03_category | Compare stock by product category | 48 lots each; Liquids highest cost proxy INR 323,405 |
| Q04_warehouse | Group by warehouse including unknown | Mumbai DC 71 lots; 4 unknown |
| Q05_expiryBands | Group by days until expiry | 17 expired; 9 within 0–30 days, including 3 zero-stock lots |
| Q06_nearExpiryStock | Filter 0–30 days with positive stock | 6 lots, 380 packs, INR 22,180 |
| Q07_expiredStock | Filter expired lots with positive stock | 17 lots, 1,785 packs, INR 97,200 |
| Q08_earliestNonexpired | Filter available, sort expiry, project first five | Exact five batch IDs in output |
| Q09_supplier | Group by supplier | 48 lots each |

These outputs demonstrate filtering, grouping, projection, sorting, limiting and summation. Prioritise verification of synthetic expired/near-expiry lot records; no medical advice or actual dispensing decisions. Stock values use gross cost and include expired items unless specifically filtered; no sales, profit or regulatory compliance claims. The inventory snapshot is one day, not a demand forecast.
