# Data dictionary
| Field | Cleaned BSON type | Definition / rule |
|---|---|---|
| _id | int | Unique synthetic storage-row key |
| batchId | string | Business identifier LOT + four digits; unique cleaned |
| snapshotDate | date | 2026-11-30, UTC midnight |
| product.sku | string | Fictional product key (PH + 3 digits) |
| product.name | string | Fictional stock product name |
| product.category | string | Tablets, Capsules, Liquids or Topicals |
| product.unitCost | int | Synthetic per-pack acquisition cost in INR, positive |
| supplier.supplierId | string | Fictional supplier key |
| supplier.name | string | Fictional supplier name |
| inventory.warehouse | string or null | Generic warehouse; null = unknown |
| inventory.receivedDate | date | Batch receipt date, no later than snapshot |
| inventory.expiryDate | date | Lot expiry date, after receipt |
| inventory.quantity | int | Stock packs, >=0; not dose quantity |
| inventory.status | string | Expired, Out of stock, Available under synthetic rule |
| inventory.stockValue | int | Quantity × unit cost, INR; gross acquisition-cost proxy |
| inventory.daysToExpiry | long (int64) | UTC calendar days from snapshot date to expiry |
| inventory.expiryBand | string | Expired, 0-30 days, 31-90 days, 91+ days |

Raw dates are strings YYYY-MM-DD or expiry YYYY/MM/DD; quantities may be numbers or numeric strings. Other raw quality issues documented. Zero quantity is meaningful, not missing. A negative days-to-expiry value denotes an already expired lot. No actual patient, prescription or dosage data.
