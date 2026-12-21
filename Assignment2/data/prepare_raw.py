"""Recreate Atlas raw JSON from SCMS's publicly accessible CSV; Python standard library only."""
import csv, json, pathlib, sys, urllib.request, hashlib
URL="https://raw.githubusercontent.com/MSadriAghdam/Supply-Chain-Prediction_Neural-Network-ML/main/SCMS_Delivery_History_Dataset.csv"
source=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "SCMS_Delivery_History_Dataset.csv")
if not source.exists():
    urllib.request.urlretrieve(URL,source)
print("SHA256:", hashlib.sha256(source.read_bytes()).hexdigest())
rows=list(csv.DictReader(source.open(encoding="utf-8-sig")))
docs=[]
for r in rows:
    docs.append({"_id":int(r["ID"]),"order":{"po":r["PO / SO #"],"shipmentRef":r["ASN/DN #"],"country":r["Country"],"route":r["Fulfill Via"],"mode":r["Shipment Mode"]},"product":{"group":r["Product Group"],"subcategory":r["Sub Classification"],"vendor":r["Vendor"]},"delivery":{"scheduled":r["Scheduled Delivery Date"],"actual":r["Delivered to Client Date"]},"commercial":{"quantity":r["Line Item Quantity"],"lineValue":r["Line Item Value"],"packPrice":r["Pack Price"],"freight":r["Freight Cost (USD)"],"weight":r["Weight (Kilograms)"]}})
assert len(docs)==10324 and len({d["_id"] for d in docs})==10324
out=source.parent/"shipment_lines_raw.json"
out.write_text(json.dumps(docs,ensure_ascii=False,indent=2),encoding="utf-8")
print(f"Wrote {len(docs)} lines to {out}")
