"""Execute exact complete input-driven listings in fresh processes.
Expected financial values derive from Fraction or exact decimal fixtures.
"""
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
import hashlib, sys, subprocess, tempfile, re, json, os

root=Path(sys.argv[1]);out_path=Path(sys.argv[2])
assert not out_path.exists()
def block(n,i):
    p=next(root.glob(f"1.{n:02}-*.md")) if n!=13 else next((root/"solutions").glob("*.md"))
    b=re.findall(r"(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$",p.read_text())[i][1]
    return p,b
programs={name:block(*loc) for name,loc in {"float":(10,24),"project":(12,14),"savings":(13,17),"trade":(13,18),"reconciliation":(13,19),"capstone":(13,22)}.items()}
rows=[]
def case(label,program,values,expected,absent=()):
    p,source=programs[program]
    proc=subprocess.run([sys.executable,"-c",source],input="\n".join(values)+"\n",text=True,capture_output=True,timeout=15,env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"})
    text=" ".join(proc.stdout.split())
    ok=proc.returncode==0 and not proc.stderr and all(x in text for x in expected) and all(x not in text for x in absent)
    rows.append(dict(label=label,program=program,source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),fence_sha256=hashlib.sha256(source.encode()).hexdigest(),stdin=values,expected=expected,absent=absent,stdout=proc.stdout,stderr=proc.stderr,exit_code=proc.returncode,passed=ok))
    print("PASS" if ok else "FAIL",label,repr(text[-280:]),proc.stderr[-200:])
def money(value):
    with localcontext() as ctx:
        ctx.prec=120
        return f"${(D(value.numerator)/D(value.denominator)).quantize(D('.01'),rounding=ROUND_HALF_UP):,.2f}"
F=Fraction
case("float negative growth factor","float",["100","-150","2"],["Growth factor must be positive"],["Future value:"])
case("float zero growth at zero horizon","float",["100","-100","0"],["Growth factor must be positive"],["Future value:"])
case("float overflow during power","float",["1e308","100","1024"],["Result is outside the supported numerical range"],["Future value:"])
case("float nonfinite product","float",["1e308","100","1"],["Result is outside the supported numerical range"],["Future value:"])
case("float horizon bound","float",["100","0","10001"],["Number of years exceeds"],["Future value:"])
case("float ordinary","float",["100","5","2"],["Future value: $110.25"])
for r,y,m in [("-100","0","1"),("-100","1","1"),("-1201","2","12")]:
    case("project invalid growth "+r+"/"+y+"/"+m,"project",["2","100",r,y,m],["Growth factor must be positive"],["FUTURE VALUE RESULTS"])
case("project count bound","project",["2","100","0","10001","1"],["Compounding periods exceed"],["FUTURE VALUE RESULTS"])
case("project frequency bound","project",["2","100","0","1","367"],["Compounding frequency exceeds"],["FUTURE VALUE RESULTS"])
for name,values in [
("negative simple time",["1","100","5","-1"]),
("zero quantity",["4","5","8","0"]),
("negative quantity",["4","5","8","-2"]),
("negative purchase",["4","-5","8","2"]),
("negative sale",["4","5","-8","2"]),
("negative fee",["5","100","-1"]),
("negative fee amount",["5","-100","1"]),
]:
    case("project "+name,"project",values,["Invalid input:"],["RESULTS","Status: PROFIT","Status: LOSS","Status: BREAK-EVEN"])
case("project undefined return","project",["4","0","1","1"],["Profit/Loss: $1.00","Return: undefined"])
case("project HALF_UP principal display","project",["1","1.005","0","1"],["Principal: $1.01","Ending Balance: $1.01"])
case("project negative supported rate","project",["2","100","-10","2","1"],["Future Value: "+money(F(100)*F(".9")**2)])
case("project monthly oracle","project",["2","15000","5","10","12"],["Future Value: "+money(F(15000)*(1+F(".05")/12)**120)])
for program,menu,status in [("project",["6"],"WITHIN TOLERANCE"),("reconciliation",[],"RECONCILED"),("capstone",["6"],"RECONCILED")]:
    case(program+" rounded boundary false match",program,menu+["3.0000000000000000000000000001","2","1"],["RECONCILIATION EXCEPTION"],["Status: "+status])
    case(program+" exact tolerance control",program,menu+["3.0000000000000000000000000001","2","1.0000000000000000000000000001"],["Status: "+status])
    case(program+" negative balance control",program,menu+["-1","-2","1"],["Status: "+status])
case("savings fractional periods rounded to integral","savings",["100","5","1.0000000000000000000000000001","1"],["Invalid financial input."],["Future value:"])
case("savings exact half-year","savings",["10000","5","0.5","12"],["Future value: "+money(F(10000)*(1+F(".05")/12)**6)])
case("savings excessive period count","savings",["100","0","10001","1"],["Invalid financial input."],["Future value:"])
case("savings frequency bound","savings",["100","0","1","367"],["Invalid financial input."],["Future value:"])
case("capstone negative simple time","capstone",["1","100","5","-1"],["Invalid financial input."],["Interest:"])
case("capstone excessive period count","capstone",["2","100","0","10001"],["Invalid financial input."],["Future value:"])
for program,values in [("project",["1","1e101"]),("capstone",["1","1e101"]),("savings",["1e101"]),("trade",["1e101"]),("reconciliation",["1e101"])]:
    extra={"project":["5","1"],"capstone":["5","1"],"savings":["5","1","1"],"trade":["1","1","0"],"reconciliation":["0","0"]}[program]
    case(program+" exponent envelope",program,values+extra,["Invalid input:" if program=="project" else "Invalid financial input."])
for program,values in [("project",["1","0."+"0"*255+"1"]),("capstone",["1","0."+"0"*255+"1"]),("savings",["0."+"0"*255+"1"]),("trade",["0."+"0"*255+"1"]),("reconciliation",["0."+"0"*255+"1"])]:
    # include remaining valid inputs, to distinguish rejection of long text
    extra={"project":["5","1"],"capstone":["5","1"],"savings":["5","1","1"],"trade":["1","1","0"],"reconciliation":["0","0"]}[program]
    case(program+" length envelope",program,values+extra,["Invalid input:" if program=="project" else "Invalid financial input."])
case("trade fees independently posted","trade",["50","58","100","1"],["Purchase fee: $50.00","Sale fee: $58.00","Net profit/loss: $692.00","Return: 13.70%"])
case("project posted fee","project",["5","100.50","1"],["Fee: $1.01","Total Paid: $101.51"])
case("capstone posted fee","capstone",["5","100.50","1"],["Fee: $1.01","Total paid: $101.51"])
case("capstone negative supported rate","capstone",["2","100","-10","2"],["Future value: $81.00"])
passed=sum(r["passed"] for r in rows);out_path.write_text(json.dumps(dict(total=len(rows),passed=passed,failed=len(rows)-passed,rows=rows),indent=2)+"\n")
print(f"TOTAL {passed}/{len(rows)} passed; {len(rows)-passed} failed")
sys.exit(passed!=len(rows))
