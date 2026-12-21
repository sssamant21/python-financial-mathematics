"""Supplemental bounded preflight for the exact Chapter 19 project listing."""
import hashlib
import json
import re
from fractions import Fraction
from pathlib import Path
import unittest

BOOK = Path(__file__).resolve().parents[2]
SOURCE = BOOK / 'chapter-19/19.14-chapter-project-financial-data-pipeline.md'
MAX_BYTES = 4096
MAX_DIGITS = 32
MAX_EXPONENT = 100
CLOSE = re.compile(r'[+]?(?P<mantissa>[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE](?P<exponent>[+-]?[0-9]{1,3}))?')
CUTOFF = '2026-01-07T12:00:00Z'

def load_source():
    listing, = [b for b in re.findall(r'^~~~python\n(.*?)^~~~', SOURCE.read_text(), re.M|re.S)
                if 'def run_pipeline' in b]
    ns = {'__name__': 'chapter_19_source'}
    exec(compile(listing, str(SOURCE), 'exec'), ns)
    return ns

def preflight(raw, decision, source):
    if type(raw) is not bytes or len(raw) > MAX_BYTES:
        raise ValueError('external raw byte limit')
    if type(decision) is not str or len(decision) > 40:
        raise ValueError('external cutoff length')
    # Bound nesting before JSON construction; ignore brackets within quoted strings.
    depth = 0
    quoted = escaped = False
    for ch in raw:
        if quoted:
            if escaped:
                escaped = False
            elif ch == 92:
                escaped = True
            elif ch == 34:
                quoted = False
        elif ch == 34:
            quoted = True
        elif ch in (91, 123):
            depth += 1
            if depth > 2:
                raise ValueError('external nesting limit')
        elif ch in (93, 125):
            depth -= 1
            if depth < 0:
                raise ValueError('invalid nesting')
    def reject_number(value):
        raise ValueError('external string fields required')
    try:
        rows = json.loads(raw.decode('utf-8'), object_pairs_hook=source['no_duplicates'],
                          parse_constant=reject_number, parse_int=reject_number,
                          parse_float=reject_number)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError('invalid external JSON') from exc
    if type(rows) is not list or len(rows) != 2:
        raise ValueError('external pair required')
    for row in rows:
        if type(row) is not dict or set(row) != source['FIELDS'] or any(type(v) is not str for v in row.values()):
            raise ValueError('external string fields required')
        m = CLOSE.fullmatch(row['close'])
        if (m is None or len(m['mantissa'].replace('.', '')) > MAX_DIGITS
                or abs(int(m['exponent'] or '0')) > MAX_EXPONENT):
            raise ValueError('external decimal syntax or size limit')
    # Preserve original raw bytes and source validation (including timestamp,
    # comparable instrument, positivity and availability); never reserialize.
    return source['run_pipeline'](raw, decision)

def run():
    source = load_source()
    original = source['run_pipeline']
    calls = []
    def counted(raw, decision):
        calls.append((raw, decision))
        return original(raw, decision)
    source['run_pipeline'] = counted
    raw = source['example']()
    rows = json.loads(raw)
    def pair(c1, c2):
        return json.dumps([dict(rows[0],close=c1),dict(rows[1],close=c2)]).encode()
    def accept(name, data, expected):
        count = len(calls)
        output, meta = preflight(data, CUTOFF, source)
        assert calls[count:] == [(data,CUTOFF)]
        assert (output, meta) == original(data,CUTOFF)
        assert Fraction(json.loads(output)['simple_return']) == expected
        assert meta['input_sha256'] == hashlib.sha256(data).hexdigest()
        assert meta['output_sha256'] == hashlib.sha256(output).hexdigest()
        print('PASS', name)
    def block(name, data, cutoff=CUTOFF):
        count = len(calls)
        try:
            preflight(data, cutoff, source)
        except ValueError:
            assert len(calls) == count, name
        else:
            raise AssertionError(name)
        print('PASS', name)
    def source_reject(name, data, cutoff=CUTOFF):
        count = len(calls)
        try:
            preflight(data, cutoff, source)
        except ValueError:
            assert calls[count:] == [(data,cutoff)], name
        else:
            raise AssertionError(name)
        print('PASS', name)
    accept('ordinary 3/200', raw, F(3,200))
    accept('exact raw limit',raw+b' '*(MAX_BYTES-len(raw)),F(3,200))
    accept('32 digits',pair('1'+31*'0','2'+31*'0'),F(1))
    accept('positive exponent boundary',pair('1e100','2e100'),F(1))
    accept('negative exponent boundary',pair('1e-100','2e-100'),F(1))
    special = json.dumps([dict(r,instrument='[{"\\}]') for r in rows]).encode()
    accept('quoted structural characters',special,F(3,200))
    block('one byte beyond limit',raw+b' '*(MAX_BYTES+1-len(raw)))
    block('33 digits',pair('1'+32*'0','2'))
    block('positive exponent beyond limit',pair('1e101','2e101'))
    block('negative exponent beyond limit',pair('1e-101','2e-101'))
    block('huge textual exponent',pair('1e9999999999999999999','2'))
    block('non-ASCII digits',pair('١٠٠','101.50'))
    block('nonfinite decimal',pair('100','NaN'))
    block('duplicate close',raw.replace(b'"close":"100.00"',b'"close":"100.00","close":"90"'))
    block('nested object',raw.replace(b'"close":"100.00"',b'"close":{"v":"100"}'))
    block('deeply nested array',b'['*1500+b']'*1500)
    block('numeric close',raw.replace(b'"close":"100.00"',b'"close":100.00'))
    block('invalid UTF-8',raw+b'\xff')
    block('oversized cutoff',raw,'x'*41)
    source_reject('zero close delegated',pair('0','100'))
    source_reject('currency delegated',raw.replace(b'USD',b'EUR'))
    source_reject('availability delegated',raw,'2026-01-06T21:00:00Z')
    # Safely sized counterexamples: existing source deliberately has no such limits.
    for name,data in [('oversize raw',raw+b' '*(MAX_BYTES+1-len(raw))),
                      ('33 digits',pair('1'+32*'0','2'+32*'0')),
                      ('exponent 101',pair('1e101','2e101'))]:
        original(data,CUTOFF)
        print('SOURCE accepts outside supplemental policy:',name)
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(source['PipelineTests'])
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    assert result.wasSuccessful()
    print('22 supplemental cases; 3 source policy-limit demonstrations; 12 native tests')

F=Fraction
if __name__ == '__main__':
    run()
