// Supplemental fixture reconciliation. Run with node batch-revision.mjs.
const source="id,case,month,cents\nC1,combined,0,100\nS1,split,0,60\nD1,delayed,1,60\nS2,split,0,40\nD2,delayed,0,40";
const original=source.split("\n").slice(1).map(line=>line.split(","));
const latest=original.map(([id,c,m,n])=>[id,c,m,id==="S1"?"40":id==="S2"?"60":n]);
const manifests=new Map([["batch-A/1",original],["batch-A/2",latest],["batch-B/2",latest]]);
function reconcile(expected,batch,revision,rows){
  const key=batch+"/"+revision;
  if(key!==expected || !manifests.has(key)) throw Error("wrong batch/revision");
  const ref=new Map(manifests.get(key).map(([id,...fields])=>[id,JSON.stringify(fields)]));
  for(const [id,...fields] of rows){
    if(ref.get(id)!==JSON.stringify(fields)) throw Error("wrong event");
    ref.delete(id);
  }
  if(ref.size) throw Error("missing event");
}
// With arguments, emit a dated CSV only after the whole envelope reconciles.
if(process.argv.length>2){
  const {readFileSync}=await import("node:fs");
  const [expected,path]=process.argv.slice(2);
  const raw=new TextDecoder("utf-8",{fatal:true}).decode(readFileSync(path));
  const envelope=JSON.parse(raw,(key,value,context)=>{
    // Check the original integer spelling before binary rounding can alias a revision.
    if(key==="revision" && typeof value==="number" && !/^[1-9][0-9]*$/.test(context?.source ?? ""))
      throw Error("invalid batch envelope revision token");
    return value;
  });
  // Only the envelope may be an object; event rows must be string arrays.
  const keys=new Set();
  for(const m of raw.matchAll(/"(?:\\.|[^"\\])*"\s*(:)?/g)){
    if(!m[1]) continue;
    const key=JSON.parse(m[0].slice(0,-1));
    if(keys.has(key)) throw Error("duplicate envelope field: "+key);
    keys.add(key);
  }
  if(!envelope || (Object.keys(envelope).length!==3 || !["batch","revision","rows"].every(k=>Object.hasOwn(envelope,k)))
     || typeof envelope.batch!=="string" || !Number.isSafeInteger(envelope.revision)
     || envelope.revision<1 || !Array.isArray(envelope.rows)
     || !envelope.rows.every(row=>Array.isArray(row) && row.length===4
         && row.every(value=>typeof value==="string")))
    throw Error("invalid batch envelope");
  const {batch,revision,rows}=envelope;
  reconcile(expected,batch,revision,rows);
  // Every field here already matched the closed fixture manifest.
  console.log(["case,month,cents",...rows.map(row=>row.slice(1).join(","))].join("\n"));
}else{
function totals(rows){return rows.filter(r=>r[1]==="split").reduce((s,r)=>s+Number(r[3]),0)}
if(totals(original)!==100 || totals(latest)!==100) throw Error("fixture total");
for(const [expected,batch,rev,rows,reason] of [
 ["batch-A/1","batch-A",1,original,null],["batch-A/2","batch-A",2,[...latest].reverse(),null],
 ["batch-A/2","batch-A",1,original,"wrong batch/revision"],["batch-A/2","batch-B",2,latest,"wrong batch/revision"],
 ["batch-A/2","batch-A",2,original,"wrong event"]]){
 let result=null;try{reconcile(expected,batch,rev,rows)}catch(e){result=e.message}
 if(result!==reason) throw Error("unexpected result: "+result);
 console.log(expected,batch,rev,result??"accepted");
}
}
