# Embedded shipment-line data dictionary

One document represents one source commodity line item (not a unique shipment, patient or order). Each document embeds four aspects of the same line. PO and shipment references recur across lines and are not foreign keys to separate collections. Retain unique numeric source ID as MongoDB _id. No external references are expected; raw-to-clean relationship is one-to-one via _id.

| Field | Clean BSON type | Meaning, units and missingness |
|---|---|---|
| _id | int | Unique source ID, required |
| order.po | string | Purchase/sales order number; repeated across line items, required |
| order.shipmentRef | string | Shipment ASN/DN reference; repeated, required |
| order.country | string | Destination country, required |
| order.route | string | Direct Drop or From RDC, required |
| order.mode | string/null | Air, Air Charter, Truck, Ocean; N/A converted to null |
| product.group | string | Source product group: ARV, HRDT, ACT, ANTM, MRDT, required |
| product.subcategory | string | Source classification; required |
| product.vendor | string | Recorded vendor label; SCMS from RDC is a route-related label, not necessarily manufacturer |
| delivery.scheduled | date | Scheduled date, UTC midnight, required |
| delivery.actual | date | Actual delivery date, UTC midnight, required |
| delivery.delayDays | int/long | Actual minus scheduled calendar days; negative means early |
| delivery.status | string | Late if delayDays > 0; otherwise On time or early |
| commercial.quantity | int | Number of packs, positive, required; packs differ in contents |
| commercial.lineValue | double | Reported commodity value (USD), nonnegative, required |
| commercial.packPrice | double | Reported price per pack (USD), nonnegative, required |
| commercial.freight | double/null | Numeric reported freight USD, null if narrative or unavailable; not used for total cost |
| commercial.weight | double/null | Numeric weight kg, null if narrative or unavailable; not used for analysis |
| commercial.priceVariance | double | Reported value minus quantity × pack price, rounded to cents; retained for QA |

Raw dates and measures are strings; all raw labels remain preserved in shipment_lines_raw. Nonselected source columns are available in the original CSV. No patient-level data. Numeric doubles are used for classroom aggregation; round money output to cents. Not a financial reconciliation system.
