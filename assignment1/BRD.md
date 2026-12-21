# Business Requirements Document
Nikhil Lohni | 075034 | Section K | BDMA Assignment 1

## Business context
A fictional pharmaceutical distributor needs a reliable batch-level inventory register to monitor quantities, stock value and expiry exposure across products, suppliers and warehouses.

## Scope and objectives
Create a reproducible synthetic 30 November 2026 inventory snapshot. One document per batch, with embedded product, supplier and inventory details. Generate 200 raw documents including controlled quality issues. Maintain separately stored raw and cleaned versions of one logical dataset.

## Requirements
- Define and document the data model, types, units and constraints.
- Validate identifiers, exact duplicates, missing values, category/status consistency, quantity, dates, embedded relationships and compatible totals.
- Preserve raw data, apply only justified corrections, document affected counts and repeat checks.
- Demonstrate MongoDB filtering, projection, sorting, grouping and summary analysis.
- Provide actual query outputs, scripts, relationship model and one-page report; no dashboards.

## Acceptance criteria
Clean batch IDs unique; quantities nonnegative integers; dates stored as BSON dates; received date no later than snapshot and strictly earlier than expiry; allowed category/status; stock value equals quantity × cost. Null warehouse retained and documented. Expired batches are valid inventory observations and are not labelled available. No actual medicine, dispensing, patient data or clinical guidance.
