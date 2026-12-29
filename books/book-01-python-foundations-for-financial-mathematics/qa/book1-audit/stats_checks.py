"""Run from Book 1 root after stats_review.py. Execute only trusted manuscript code."""
import csv
import math
import sys
import types
from collections import Counter
from decimal import Decimal as D, getcontext
from tempfile import TemporaryDirectory
import numpy as np
from scipy import stats as st
from pathlib import Path

import audit as a

getcontext().prec = 80
tracker = a.q / 'sections.csv'
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row['section'].startswith('15.'):
        i = int(row['section'][3:])
        p = Path(row['path'])
        if a.blob(p) != row['blob']:
            raise RuntimeError(p)
        mod = types.ModuleType(f'stats{i}')
        sys.modules[mod.__name__] = mod
        exec(compile(a.blocks(p.read_text())[0], str(p), 'exec'), mod.__dict__)
        modules[i] = mod

m = modules


def check(i, label, actual, expected, exact=False):
    ok = actual == expected if exact else math.isclose(
        actual, float(expected), rel_tol=2e-12, abs_tol=2e-12)
    if not ok:
        raise ValueError(i, label, actual, expected)
    results.append((f'15.{i}', label, actual, expected, 'exact' if exact else 'close'))


def series(i, name, values, expected):
    check(i,name+' length',len(values),len(expected),True)
    for k,(u,v) in enumerate(zip(values,expected)):
        check(i,f'{name} {k}',u,v)

xs,ys=[-2.,1.,1.,5.,8.],[1.,3.,4.,2.,9.]
x,y=np.array(xs),np.array(ys)
r=[-.04,-.01,0.,.02,.08]
z=np.array(r)
desc=m[1].describe(xs)
for key,val in dict(mean=x.mean(),median=np.median(x),minimum=x.min(),maximum=x.max(),
                    range=np.ptp(x),population_variance=x.var(),population_sd=x.std(),
                    sample_variance=x.var(ddof=1),sample_sd=x.std(ddof=1),
                    negative_fraction=np.mean(x<0)).items():
    check(1,key,desc[key],val)
for p in [.01,.25,.5,.73,.99,1.]:
    check(2,f'type7 {p}',m[2].quantile_type7(xs,p),np.quantile(x,p))
    check(2,f'rank {p}',m[2].nearest_rank_quantile(xs,p),np.quantile(x,p,method='inverted_cdf'))
    check(8,f'percentile {p}',m[8].percentile(xs,p),np.quantile(x,p))
check(2,'weighted',m[2].weighted_mean(xs,ys),np.average(x,weights=y))
for d in [0,1]:
    moments=m[3].moments(xs,d)
    for key,val in dict(mean=x.mean(),variance=x.var(ddof=d),standard_deviation=x.std(ddof=d)).items():
        check(3,f'{key} ddof {d}',moments[key],val)
    check(5,f'cov {d}',m[5].covariance(xs,ys,d),np.cov(x,y,ddof=d)[0,1])
    check(5,f'portfolio {d}',m[5].two_asset_variance(xs,ys,.6,d),(.6*x+.4*y).var(ddof=d))
check(3,'downside',m[3].downside_deviation(r),np.sqrt(np.mean(np.minimum(z,0)**2)))
mom=m[4].standardized_moments(xs)
for key,val in dict(skewness=st.skew(x),kurtosis=st.kurtosis(x,fisher=False),excess_kurtosis=st.kurtosis(x)).items():
    check(4,key,mom[key],val)
check(4,'adjusted skew',m[4].adjusted_sample_skewness(xs),st.skew(x,bias=False))
check(4,'adjusted excess',m[4].adjusted_sample_excess_kurtosis(xs),st.kurtosis(x,bias=False))
check(5,'correlation',m[5].correlation(xs,ys),np.corrcoef(x,y)[0,1])
check(6,'pearson',m[6].pearson(xs,ys),st.pearsonr(x,y).statistic)
check(6,'spearman',m[6].spearman(xs,ys),st.spearmanr(x,y).statistic)
series(6,'midranks',m[6].average_tie_ranks(xs),st.rankdata(x))
check(7,'mean',m[7].sample_mean(xs),x.mean())
check(7,'variance',m[7].sample_variance(xs),x.var(ddof=1))
check(7,'SE',m[7].standard_error_mean(xs),st.sem(x))
check(7,'FPC',m[7].finite_population_correction(10,100),np.sqrt(.9))
series(8,'t',m[8].t_mean_ci(xs,float(st.t.ppf(.975,4))),st.t.interval(.95,4,loc=x.mean(),scale=st.sem(x)))
series(8,'z',m[8].normal_approx_mean_ci(xs),st.norm.interval(.95,loc=x.mean(),scale=st.sem(x)))
for k in [0,3,10]:
    series(8,f'wilson {k}',m[8].wilson_proportion_ci(k,10),st.binomtest(k,10).proportion_ci(method='wilson'))
check(9,'t statistic',m[9].one_sample_t_statistic(xs,1),st.ttest_1samp(x,1).statistic)
check(9,'sign excluding ties',m[9].exact_sign_test_p(xs,1),st.binomtest(2,3).pvalue)
check(9,'two sided',m[9].normal_two_sided_p(1.96),2*st.norm.sf(1.96))
fit=m[10].ols_simple(xs,ys)
ref=st.linregress(x,y)
for key,val in dict(intercept=ref.intercept,slope=ref.slope,slope_standard_error=ref.stderr,r_squared=ref.rvalue**2).items():
    check(10,key,fit[key],val)
pred=[m[10].predict(fit,v) for v in xs]
series(10,'prediction',pred,ref.intercept+ref.slope*x)
check(10,'RMSE',m[10].rmse(ys,pred),np.sqrt(np.mean((y-pred)**2)))
prices=[100,101,103,102,105]
market=[100,102,104,103,106]
u=np.diff(prices)/prices[:-1]
v=np.diff(market)/market[:-1]
series(11,'simple',m[11].simple_returns(prices),u)
series(11,'log',m[11].log_returns(prices),np.diff(np.log(prices)))
check(11,'wealth',m[11].cumulative_return(r),np.prod(1+z)-1)
check(11,'sample vol',m[11].sample_volatility(r),z.std(ddof=1))
check(11,'annual vol',m[11].annualized_volatility(r,12),z.std(ddof=1)*np.sqrt(12))
for alpha,n in [(.2,1),(.25,2)]:
    check(11,f'VaR {alpha}',m[11].historical_var(r,alpha),-np.sort(z)[n-1])
    check(11,f'ES {alpha}',m[11].historical_expected_shortfall(r,alpha),-np.sort(z)[:n].mean())
for w in [3,4,5]:
    windows=np.lib.stride_tricks.sliding_window_view
    xx,yy,zz=[windows(t,w) for t in [x,y,z]]
    series(12,f'mean {w}',m[12].rolling_mean(xs,w),xx.mean(axis=1))
    series(12,f'sd {w}',m[12].rolling_sample_std(xs,w),xx.std(axis=1,ddof=1))
    series(12,f'corr {w}',m[12].rolling_correlation(xs,ys,w),[np.corrcoef(b,c)[0,1] for b,c in zip(xx,yy)])
    series(12,f'compound {w}',m[12].rolling_compounded_return(r,w),np.prod(1+zz,axis=1)-1)
    series(15,f'rolling {w}',m[15].rolling(xs,w),xx.mean(axis=1))
check(12,'undefined correlation',m[12].rolling_correlation(xs,ys,2)[1],None,True)
check(12,'lag',m[12].lagged_signal([1,2,3]),[None,1,2],True)
check(13,'future data',m[13].audit_asof([(1,2),(2,2),(3,2)]),[True,False,False],True)
check(13,'survivor',m[13].survivor_mean([.2,-.5],[True,False]),.2)
check(13,'Bonferroni',m[13].bonferroni_threshold(.05,20),.0025)
b=x-x.mean()
check(13,'lag one',m[13].lag_one_autocorrelation(xs),np.correlate(b,b,'full')[len(x)]/(b@b))
fixture=a.blocks(next(Path('chapter-15').glob('15.14*')).read_text(),'csv')[0]
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'data.csv'
    path.write_text(fixture)
    dates,asset,benchmark=m[14].load_prices_csv(path)
    check(14,'asset',asset,prices,True)
    check(14,'benchmark',benchmark,market,True)
    for case,old,new in [('duplicate',dates[1],dates[0]),('lost precision',',101,',',100.000000000000001,'),
                         ('extra column',',101,',',101,1,'),('nonfinite',',101,',',NaN,')]:
        path.write_text(fixture.replace(old,new))
        try:
            m[14].load_prices_csv(path)
        except ValueError:
            check(14,case,'rejected','rejected',True)
        else:
            raise AssertionError(case)
summary=m[14].report(asset,benchmark)
for key,val in dict(observations=len(u),mean_return=u.mean(),volatility=u.std(ddof=1),
                    cumulative_return=prices[-1]/prices[0]-1,correlation=np.corrcoef(u,v)[0,1]).items():
    check(14,key,summary[key],val)
model=st.linregress(v,u)
for key,val in dict(alpha=model.intercept,beta=model.slope,r2=model.rvalue**2,
                    sse=np.sum((u-model.intercept-model.slope*v)**2)).items():
    check(14,key,summary['regression'][key],val)
series(14,'CI',summary['normal_ci_approx'],st.norm.interval(.95,loc=u.mean(),scale=st.sem(u)))
series(14,'rolling',summary['rolling_mean'],np.convolve(u,[.5,.5],'valid'))
for key,val in dict(var=-min(u),es=-min(u),tail_count=1).items():
    check(14,key,summary['historical_tail'][key],val)
check(15,'mean',m[15].mean([1,2,3]),2)
check(15,'sample sd',m[15].sd([.01,.02,.03]),.01)
check(15,'correlation',m[15].corr([1,2,3],[6,4,2]),-1)
check(15,'compound loss',m[15].cumulative([.1,-.1]),-.01)
check(15,'Bonferroni',m[15].bonferroni(.05,20),.0025)
def prior(section):
    row = next(r for r in rows if r['section']==section)
    path = Path(row['path'])
    if a.blob(path) != row['blob']:
        raise RuntimeError(path)
    mod = types.ModuleType('prior'+section)
    exec(compile(max(a.blocks(path.read_text()),key=len),str(path),'exec'),mod.__dict__)
    return mod


vol, cov = prior('13.11'), prior('14.11')
check(3,'13.11 downside',m[3].downside_deviation(r),vol.downside_deviation(r))
check(5,'14.11 covariance',m[5].covariance(xs,ys,1),cov.sample_covariance(xs,ys))
check(6,'14.11 Pearson',m[6].pearson(xs,ys),cov.correlation(xs,ys))
check(11,'13.11 sample',m[11].sample_volatility(r),vol.sample_volatility(r))
series(12,'13.11 rolling',m[12].rolling_sample_std(r,3),vol.rolling_sample_volatility(r,3))
tail=[-.1,-.05,.01,.02]
check(15,'exercise 31 via 15.11',m[11].historical_var(tail,.25),.10)
check(15,'exercise 32 via 15.11',m[11].historical_expected_shortfall(tail,.5),.075)
counts = Counter(r[0] for r in results)
for row in rows:
    if row['section'] in counts:
        row.update(benchmarks=counts[row['section']], math_finance='selected statistical checks only',
                   sources='retrieved, see stats_sources.tsv')
with (a.q/'stats_checks.csv').open('w', newline='') as out:
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(['section', 'case', 'observed', 'reference', 'comparison'])
    writer.writerows(results)
with tracker.open('w', newline='') as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(results), sum(int(r['benchmarks'] or 0) for r in rows), Counter(r['strict'] for r in rows))
