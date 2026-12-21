# Data model
```mermaid
flowchart TD
  R["shipment_lines_raw: _id"] -->|"1 : 1, same source ID"| C["shipment_lines_clean: _id"]
  C --> O[order: PO, ASN/DN, country, route, mode]
  C --> P[product: group, subcategory, vendor]
  C --> D[delivery: planned, actual, delay, status]
  C --> M[commercial: quantity, value, price, freight, weight]
```
A shipment or purchase order can contain many commodity lines; neither number is unique. Embedding keeps the fields needed for both questions together, without inventing vendor or product dimension tables. The $lookup reconciliation checks that every clean line maps to exactly one raw line.
