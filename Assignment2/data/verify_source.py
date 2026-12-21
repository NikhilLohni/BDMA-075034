"""Independent CSV checks, run before MongoDB analysis. Standard library only."""
import csv, collections, datetime as dt, decimal, json,sys
D=decimal.Decimal
rows=list(csv.DictReader(open(sys.argv[1] if len(sys.argv)>1 else "SCMS_Delivery_History_Dataset.csv",encoding="utf-8-sig")))
def date(s): return dt.datetime.strptime(s,"%d-%b-%y").date()
def delay(r): return (date(r["Delivered to Client Date"])-date(r["Scheduled Delivery Date"])).days
def numeric(s):
    try: return D(s)
    except decimal.InvalidOperation: return None
def stats(rs):
    return {"lines":len(rs),"packs":sum(int(x["Line Item Quantity"]) for x in rs),"valueUSD":str(sum(D(x["Line Item Value"]) for x in rs)),"late":sum(delay(r)>0 for r in rs),"latePct":round(100*sum(delay(r)>0 for r in rs)/len(rs),2)}
quality={"rows":len(rows),"uniqueIDs":len(set(x["ID"] for x in rows)),"countries":len(set(x["Country"] for x in rows)),"actualDateMin":str(min(date(x["Delivered to Client Date"]) for x in rows)),"actualDateMax":str(max(date(x["Delivered to Client Date"]) for x in rows)),"scheduledDateMin":str(min(date(x["Scheduled Delivery Date"]) for x in rows)),"scheduledDateMax":str(max(date(x["Scheduled Delivery Date"]) for x in rows)),"unknownModes":sum(x["Shipment Mode"]=="N/A" for x in rows),"freightNonnumeric":sum(numeric(x["Freight Cost (USD)"]) is None for x in rows),"weightNonnumeric":sum(numeric(x["Weight (Kilograms)"]) is None for x in rows),"priceMismatchOverCent":sum(abs(D(x["Line Item Value"])-D(x["Pack Price"])*D(x["Line Item Quantity"]))>D(".01") for x in rows),"zeroValue":sum(D(x["Line Item Value"])==0 for x in rows),"early":sum(delay(x)<0 for x in rows),"sameDay":sum(delay(x)==0 for x in rows),"delayMin":min(map(delay,rows)),"delayMax":max(map(delay,rows)),"distinctPOs":len(set(x["PO / SO #"] for x in rows)),"distinctShipmentRefs":len(set(x["ASN/DN #"] for x in rows))}
groups={}
for k in ["Product Group","Country","Shipment Mode","Fulfill Via"]:
    g=collections.defaultdict(list)
    for r in rows:g[r[k]].append(r)
    groups[k]={key:stats(v) for key,v in g.items()}
print(json.dumps({"quality":quality,"overall":stats(rows),"groups":groups},indent=2,ensure_ascii=False))
