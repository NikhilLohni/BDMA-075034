// Optional mongosh runner. Use fresh database and import Raw_Data.json first.
// Run from assignment1 folder: mongosh "<your-uri>" --file 07_Scripts/Run_Queries.js
const fs=require('fs');
const d=db.getSiblingDB('pharma_inventory_repro');
function run(c,f){printjson(d.getCollection(c).aggregate(JSON.parse(fs.readFileSync(f,'utf8'))).toArray());}
run('batches_raw','03_Data_Validation/Validation_Queries.json');
// $out is intentionally not run automatically. Inspect and execute cleaning manually.
if(d.getCollectionNames().includes('batches_cleaned')){
 run('batches_cleaned','05_Post_Cleaning_Validation/Validation_Queries.json');
 run('batches_cleaned','05_Post_Cleaning_Validation/Reconciliation_Query.json');
 run('batches_cleaned','05_Post_Cleaning_Validation/Derived_Check_Query.json');
 run('batches_raw','05_Post_Cleaning_Validation/Removal_Query.json');
 run('batches_cleaned','06_MongoDB_Basic_Queries/Queries.json');
}
