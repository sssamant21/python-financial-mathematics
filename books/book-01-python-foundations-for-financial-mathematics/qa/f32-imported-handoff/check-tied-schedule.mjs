import {readFileSync} from "node:fs";
function check(x) {
  // This fixture uses integer cents, advance payments and monthly interest of 1%.
  let b=x.opening;
  if(x.closing.length!==x.payments.length) throw Error("length");
  for(const [i,p] of x.payments.entries()){
    const n=b-p, q=Math.floor(n/100), r=n%100;
    b=n+q+Number(r>50 || (r===50 && q%2===1));
    if(b!==x.closing[i]) throw Error("closing balance at period "+(i+1));
  }
  if(b!==x.settlement) throw Error("settlement");
  return b;
}
const x=JSON.parse(readFileSync(new URL("./tied-schedule.json",import.meta.url),"utf8"));
console.log(check(x));
