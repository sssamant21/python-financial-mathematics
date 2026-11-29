"""Supplemental fixture adapter; no external source authentication or FX."""
from decimal import Decimal
import re
from datetime import date

def parse(text, scale, digits):
    if type(text) is not str or len(text)>digits+scale+2:
        raise ValueError("bounded decimal text required")
    if not re.fullmatch(r"-?[0-9]{1,%d}(?:\.[0-9]{1,%d})?" % (digits,scale),text):
        raise ValueError("plain ASCII decimal text required")
    return Decimal(text)

def adapt(record, expected_date):
    if type(expected_date) is not date or type(record) is not dict:
        raise ValueError("fixture snapshot required")
    fields={"initial_investment","annual_contribution","target_balance","return_scenarios","maximum_years","currency","basis","as_of","source"}
    if set(record)!=fields:
        raise ValueError("exact schema required")
    if record["currency"]!="USD" or record["basis"]!="annual_effective_decimal":
        raise ValueError("unit mismatch")
    if record["as_of"]!=expected_date.isoformat():
        raise ValueError("snapshot mismatch")
    if type(record["source"]) is not str or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}",record["source"]):
        raise ValueError("source label required")
    n=record["maximum_years"]
    rates=record["return_scenarios"]
    if type(n) is not int or not 1<=n<=20 or type(rates) is not list or not 1<=len(rates)<=20:
        raise ValueError("fixture resource bound")
    out={k:parse(record[k],2,9) for k in ("initial_investment","annual_contribution","target_balance")}
    out.update(maximum_years=n,return_scenarios=[parse(r,6,1) for r in rates])
    if out["initial_investment"]<=0 or out["target_balance"]<=0 or out["annual_contribution"]<0 or any(not -1<r<=1 for r in out["return_scenarios"]):
        raise ValueError("fixture domain")
    return out
