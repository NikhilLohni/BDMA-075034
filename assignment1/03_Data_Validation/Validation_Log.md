# Pre-cleaning validation (Atlas, batches_raw)
| Check | Actual finding |
|---|---|
| Total records and uniqueness | 200 rows, 195 distinct batch IDs; 5 exact duplicate groups |
| Invalid batch ID / missing product or supplier IDs | 0 |
| Missing warehouse | 4 (unknown) |
| Invalid known warehouse | 0 |
| Quantity strings | 8 |
| Negative quantity | 3; minimum -1, maximum 300 |
| Dates not BSON dates | 200 records; 6 slash-formatted expiry strings |
| Invalid date chronology | 0 |
| Invalid unit cost | 0 |
| Category casing | 7 |
| Status casing | 5; no semantic mismatch for valid quantities |
| Stock value mismatch | 9, of which 6 have valid quantity |
| Product/supplier key conflicts | 0 |
| Scope | 12 SKUs and 4 suppliers |

Exact duplicate payloads compare all business attributes excluding storage _id. Values such as expired lots or zero inventory are valid operational conditions, not errors; not removed. No foreign key collection; repeated embedded entity keys checked for consistency. Pre-cleaning stock sums unsuitable because of duplicate and value errors.
