"""Render actual 21.14 source under Agg; verify readable timestamp/price semantics."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,re,sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgba
from PIL import Image
book=Path(__file__).resolve().parents[2]
p=book/'chapter-21/21.14-visualization-layer.md'
raw=p.read_bytes()
code=next(c for c in re.findall(r'```python\n(.*?)\n```',raw.decode(),re.S) if 'def plot_price_series(' in c)
print('manuscript',hashlib.sha256(raw).hexdigest(),'listing',hashlib.sha256(code.encode()).hexdigest(),'matplotlib',matplotlib.__version__)
env={'__name__':'chart_source'};exec(compile(code,str(p),'exec'),env)
fn=env['plot_price_series']
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False)
u=timezone.utc; t=datetime(2025,1,2,16,tzinfo=u)
results=[]
def record(name,call):
    before=set(plt.get_fignums())
    try:call()
    except Exception as e:results.append(False);print('FAIL',name,repr(e))
    else:results.append(True);print('PASS',name)
    finally:
        for fig in set(plt.get_fignums())-before:plt.close(fig)
def text_time(t):
    return t.astimezone(u).isoformat(sep=' ',timespec='seconds').replace('+00:00','')
def luminance(color):
    rgb=to_rgba(color)[:3]
    vals=[c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4 for c in rgb]
    return sum(w*c for w,c in zip((.2126,.7152,.0722),vals))
def contrast(a,b):
    a,b=sorted([luminance(a),luminance(b)])
    return (b+.05)/(a+.05)
def render(name,times,values,check_labels=True):
    f,a=fn(times,values,'EXAMPLE','USD','Unadjusted')
    try:
        f.canvas.draw();p=out/(name+'.png');f.savefig(p,dpi=150)
        print(' ',name,'ticks',[v.get_text().replace('\n',' ') for v in a.get_xticklabels()], 'xlim',a.get_xlim())
        assert list(a.lines[0].get_ydata())==values
        assert np.all(np.diff(a.lines[0].get_xdata(orig=False))>0)
        assert a.get_xlabel()=='Observation time (UTC)' and a.get_ylabel()=='Price (USD)' and 'Unadjusted' in a.get_title()
        assert a.lines[0].get_marker()=='o'
        assert contrast(a.lines[0].get_color(),a.get_facecolor())>=3
        assert contrast(a.xaxis.label.get_color(),f.get_facecolor())>=4.5
        with Image.open(p) as im: assert im.width==960 and im.height==720;im.verify()
        if check_labels:
            labels=[v.get_text().replace('\n',' ') for v in a.get_xticklabels() if v.get_visible()]
            assert len(labels)==len(set(labels)),labels
            assert labels[0]==text_time(times[0]) and labels[-1]==text_time(times[-1]),labels
            assert set(labels)<=set(map(text_time,times)),labels
            rects=[label.get_window_extent(f.canvas.get_renderer()) for label in a.get_xticklabels() if label.get_visible()]
            assert all(r.x0>=0 and r.y0>=0 and r.x1<=f.bbox.width and r.y1<=f.bbox.height for r in rects)
            assert all(not x.overlaps(y) for x,y in zip(rects,rects[1:]))
    finally:plt.close(f)
def reject_subsecond(stamp):
    before=set(plt.get_fignums())
    try:fn([stamp,stamp+timedelta(microseconds=1)],[100.,110.],'EXAMPLE','USD','Unadjusted')
    except ValueError:assert set(plt.get_fignums())==before
    else:raise AssertionError('subsecond timestamps accepted without supported resolution')
record('daily original example',lambda:render('daily',[t,t+timedelta(days=1)],[100.,110.]))
record('two-second intraminute',lambda:render('intraminute',[t,t+timedelta(seconds=2)],[100.,110.]))
record('one-second spacing',lambda:render('one-second',[t,t+timedelta(seconds=1)],[100.,110.]))
record('irregular seconds with offsets',lambda:render('irregular',[t,t.astimezone(timezone(timedelta(hours=-5)))+timedelta(seconds=3),t+timedelta(seconds=17),t+timedelta(minutes=1,seconds=5),t+timedelta(minutes=2)],[100.,101.,99.,102.,104.]))
record('far-date whole-second labels',lambda:render('far-date',[datetime(9999,1,2,16,0,1,tzinfo=u),datetime(9999,1,2,16,0,3,tzinfo=u)],[100.,110.]))
record('subsecond ordinary date rejected before figure',lambda:reject_subsecond(t))
record('subsecond far date rejected before figure',lambda:reject_subsecond(datetime(2200,1,2,tzinfo=u)))
print('SUMMARY',sum(results),'/',len(results),'passed')
sys.exit(not all(results))
