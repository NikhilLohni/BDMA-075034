# Post-cleaning validation
| Check | Raw | Clean |
|---|---:|---:|
| Records | 200 | 192 |
| Duplicate batch groups | 5 | 0 |
| Invalid negative quantities | 3 | 0 |
| Quantity strings | 8 | 0 |
| Non-BSON-date records | 200 | 0 |
| Slash expiry strings | 6 | 0 |
| Invalid date chronology or unit cost | 0 | 0 |
| Noncanonical categories / statuses | 7 / 5 | 0 / 0 |
| Stock value mismatches | 9 | 0 |
| Unknown warehouse | 4 | 4 |
| Missing IDs / inconsistent embedded entity keys | 0 | 0 |

All 192 cleaned rows match exactly one raw row, zero missing/multiple matches, zero unexpected identity or source-value changes. Independent calculation checks found 0 derived days or band mismatches. Raw count remains 200; the exact removed IDs are 37–39 and 196–200. All 12 SKUs and 4 suppliers remain. Clean quantities 0–300. Available, expired and out-of-stock states remain legitimate. Warehouse-specific analyses keep unknown as its own group. Gross stock value is suitable for the simulated cost-based analysis only.
