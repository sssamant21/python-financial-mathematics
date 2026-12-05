import {readFileSync} from "node:fs";
function check(x) {
  // This fixture uses integer cents, advance payments and monthly interest of 1%.
  if (!x || Object.keys(x).sort().join(",")!=="closing,opening,payments,settlement" ||
      !Array.isArray(x.payments) || !Array.isArray(x.closing) || !x.payments.length ||
      ![x.opening,x.settlement,...x.payments,...x.closing].every(v=>Number.isSafeInteger(v)&&v>=0))
    throw Error("invalid schedule fields or cents");
  let b=x.opening;
  if(x.closing.length!==x.payments.length) throw Error("invalid schedule length");
  for(const [i,p] of x.payments.entries()){
    const n=b-p, q=Math.floor(n/100), r=n%100;
    b=n+q+Number(r>50 || (r===50 && q%2===1));
    if(n<0 || b!==x.closing[i]) throw Error("invalid schedule closing balance at period "+(i+1));
  }
  if(b!==x.settlement) throw Error("invalid schedule settlement");
  return b;
}
const raw=new TextDecoder("utf-8",{fatal:true}).decode(readFileSync(process.argv[2] ?? new URL("./tied-schedule.json",import.meta.url)));
const x=JSON.parse(raw, (_key,value,context)=>{
  // Check the numeric token before trusting its binary64 representation.
  if(typeof value==="number" && !/^-?[0-9]+$/.test(context?.source ?? ""))
    throw Error("invalid schedule: integer token required (Node with JSON source context)");
  return value;
});
// The schedule schema permits only one object. Scan complete JSON string
// tokens after syntax validation; only a string followed by ':' is a key.
const keys=new Set();
for(const m of raw.matchAll(/"(?:\\.|[^"\\])*"\s*(:)?/g)){
  if(!m[1]) continue;
  const key=JSON.parse(m[0].slice(0,-1));
  if(keys.has(key)) throw Error("duplicate schedule field: "+key);
  keys.add(key);
}
console.log(check(x));
