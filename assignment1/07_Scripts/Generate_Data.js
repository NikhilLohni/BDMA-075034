function generate(){
 let seed=75034;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),pick=a=>a[Math.floor(rnd()*a.length)],pad=(n,k=3)=>String(n).padStart(k,"0");
 const catalogue=[["PH001","Fictional Tablet A","Tablets",24],["PH002","Fictional Capsule B","Capsules",36],["PH003","Fictional Oral Liquid C","Liquids",68],["PH004","Fictional Cream D","Topicals",45],["PH005","Fictional Tablet E","Tablets",20],["PH006","Fictional Capsule F","Capsules",54],["PH007","Fictional Oral Liquid G","Liquids",85],["PH008","Fictional Gel H","Topicals",61],["PH009","Fictional Tablet I","Tablets",42],["PH010","Fictional Capsule J","Capsules",32],["PH011","Fictional Oral Liquid K","Liquids",72],["PH012","Fictional Ointment L","Topicals",48]];
 const supplier=[{supplierId:"SUP001",name:"Synthetic Supplier A"},{supplierId:"SUP002",name:"Synthetic Supplier B"},{supplierId:"SUP003",name:"Synthetic Supplier C"},{supplierId:"SUP004",name:"Synthetic Supplier D"}];
 const snapshot="2026-11-30", dateOffset=n=>new Date(Date.parse(snapshot+"T00:00:00Z")+n*86400000).toISOString().slice(0,10),rows=[];
 for(let i=0;i<195;i++){let p=catalogue[i%catalogue.length],s=supplier[i%4],days=Math.floor(rnd()*401)-30,qty=pick([0,10,20,25,50,75,100,150,200,300]),received=dateOffset(-60-Math.floor(rnd()*240)),expiry=dateOffset(days);let status=days<0?"Expired":qty===0?"Out of stock":"Available";rows.push({_id:i+1,batchId:"LOT"+pad(i+1,4),snapshotDate:snapshot,product:{sku:p[0],name:p[1],category:p[2],unitCost:p[3]},supplier:{...s},inventory:{warehouse:pick(["Delhi DC","Mumbai DC","Pune DC"]),receivedDate:received,expiryDate:expiry,quantity:qty,status,stockValue:qty*p[3]}})}
 for(let i=0;i<8;i++)rows[i].inventory.quantity=String(rows[i].inventory.quantity);
 for(let i=8;i<14;i++)rows[i].inventory.expiryDate=rows[i].inventory.expiryDate.replaceAll("-","/");
 for(let i=14;i<21;i++)rows[i].product.category=rows[i].product.category.toLowerCase();
 for(let i=21;i<26;i++)rows[i].inventory.status=rows[i].inventory.status.toLowerCase();
 for(let i=26;i<30;i++)rows[i].inventory.warehouse=null;
 for(let i=30;i<36;i++)rows[i].inventory.stockValue+=100;
 for(let i=36;i<39;i++)rows[i].inventory.quantity=-1;
 for(let i=0;i<5;i++)rows.push({...JSON.parse(JSON.stringify(rows[50+i])),_id:196+i});
 return rows;
}
const fs=require('fs'), path=require('path');
fs.writeFileSync(path.join(__dirname,'../01_Data/Raw_Data.json'),JSON.stringify(generate(),null,2)+'\n');
