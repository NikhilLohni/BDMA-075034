# Cleaning trail
The MongoDB pipeline was executed on batches_raw; the final $out created batches_cleaned. The pre-clean check showed all repeated IDs had identical payloads, so keep the lowest _id. No raw collection modification.

| Action | Affected rows | Reason |
|---|---:|---|
| Remove exact duplicate copies | 5 | Identical batch payload; retain earliest storage ID |
| Convert numeric strings to integer | 8 | Consistent type |
| Convert all dates to BSON dates | 195 after dedup; 192 retained | Consistent UTC date representation; handle 6 slash expiry dates |
| Standardise category and status labels | 7 and 5 | Allowed vocabulary |
| Exclude negative quantity rows | 3 | Unknown actual quantity; do not invent stock |
| Recalculate stock totals | 6 valid-quantity mismatches | Quantity × source unit cost |
| Add daysToExpiry and expiryBand | 192 | Transparent derived snapshot metrics |
| Retain warehouse null | 4 | Unknown location, no imputation |
| Retain expired/zero inventory | All otherwise valid | Actual simulated status, not data error |

200 raw - 5 duplicate copies - 3 invalid quantities = 192 cleaned. Raw IDs 37–39 and 196–200 are excluded from the cleaned analytical version; raw kept. Nine mismatch records include three invalid negative quantity rows, so six retained valid-quantity values are corrected. Date conversion uses UTC midnight. The stock-value metric is a synthetic gross acquisition-cost proxy, not recognised inventory value or revenue.
