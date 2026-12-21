# Result evidence

- JSON files named after the pipeline contain the actual response from MongoDB Atlas on 22 December 2026 (IST).
- V03_unique_raw and V03_unique_clean return an empty documents array because no duplicate ID groups exist.
- C01_clean contains the write aggregation response; its output is empty by design. Check V02, V04 and V06 for materialized results.
- source_independent_validation.json is the separately calculated source CSV cross-check, not an Atlas output. Product, country, route and mode aggregates were compared to the observed Atlas results.
- BSON typed values in outputs are serialized using Extended JSON where applicable.
