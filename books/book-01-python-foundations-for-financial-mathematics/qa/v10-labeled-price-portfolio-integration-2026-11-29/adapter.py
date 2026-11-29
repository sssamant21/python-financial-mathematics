"""Supplemental one-period fixture policy, not a native toolkit or feed adapter."""
def portfolio_snapshot(records, weights, start, end, cutoff, currency, validate, price_return, portfolio_return):
    # Fixture requires a common exact observation interval, currency, and declared source/basis.
    if type(records) is not list or type(weights) is not dict or not records or len(records)>20:
        raise ValueError("bounded fixture collection")
    if any(type(row) is not dict or set(row)!={"instrument","first","second","basis"} or type(row["instrument"]) is not str for row in records):
        raise ValueError("invalid fixture row schema")
    if set(weights)!={r["instrument"] for r in records} or len(records)!=len(weights):
        raise ValueError("instrument coverage/duplicates")
    returns=[]
    ordered=[]
    for row in records:
        if set(row)!={"instrument","first","second","basis"} or row["basis"]!="raw_price":
            raise ValueError("fixture price basis")
        a,b=row["first"],row["second"];label=row["instrument"]
        va,vb=validate(a,cutoff),validate(b,cutoff)
        if (va.instrument!=label or vb.instrument!=label or va.currency!=currency or vb.currency!=currency
                or va.observed_at!=start or vb.observed_at!=end or va.source!=vb.source):
            raise ValueError("fixture identity, source, currency or time mismatch")
        ordered.append(label)
        returns.append(price_return(a,b,cutoff))
    return portfolio_return([weights[k] for k in ordered],returns)
