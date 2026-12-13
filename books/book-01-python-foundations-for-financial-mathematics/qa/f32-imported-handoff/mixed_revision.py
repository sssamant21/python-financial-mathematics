"""A bad record cannot be hidden behind valid, irrelevant, or not-yet-eligible data."""
import runpy
from pathlib import Path
from unittest.mock import patch
s=runpy.run_path(str(Path(__file__).with_name('revision_replay.py')))
history=s['history']
for i in (0,2):
    for change,reason in [({'value':None},'string fields required'),
                          ({'published_at':'2026-01-06T22:00:00'},'offset-aware timestamp required'),
                          ({'instrument':'OTHER','extra':1},'schema')]:
        bad=dict(history[i],**change)
        for rows in ([bad,*history],[*history,bad]):
            with patch.dict(s['ctx'],project=lambda *_: (_ for _ in ()).throw(AssertionError('unexpected projection'))):
                try: s['replay'](s['encode'](rows),s['ctx']['cutoff'])
                except ValueError as exc: assert str(exc)==reason
                else: raise AssertionError('malformed record accepted')
assert s['replay'](s['encode'](list(reversed(history))),s['ctx']['cutoff'])[1:]==s['early'][1:]
print('12 mixed histories rejected before projection; reversed valid input preserved output')
