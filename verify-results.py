"""Verify v1.1 release files and independently recalculate its BarBeR value scores.

Usage: python verify_1213_v11.py <extracted release directory>
Only the Python standard library is needed; no decoder is run.
"""

from collections import Counter, defaultdict
import csv
import hashlib
import json
from pathlib import Path
import sys


def key(value):
    value = str(value).strip()
    return value.zfill(13) if len(value) == 12 and all('0' <= c <= '9' for c in value) else value


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def verify(folder):
    if not __debug__:
        raise RuntimeError('Assertions must be enabled; do not use Python -O')
    manifest = json.loads((folder / 'manifest.json').read_text(encoding='utf-8'))
    for name, expected in manifest['files'].items():
        with (folder / name).open('rb') as stream:
            assert hashlib.file_digest(stream, 'sha256').hexdigest() == expected, name
    cases = {c['image']: c for c in json.loads((folder / 'evaluation-cases.json').read_text(encoding='utf-8'))}
    raw = [json.loads(line) for line in (folder / 'raw.jsonl').read_text(encoding='utf-8').splitlines()]
    results = {(r['image'], r['factor'], r['version']): r for r in raw}
    assert len(cases) == 8748 and len(results) == len(raw) == 34992
    assert sum(c['evaluable'] for c in cases.values()) == 8122
    rows = read_csv(folder / 'scores.csv')
    assert len(rows) == len({(r['image'], r['factor']) for r in rows}) == 17496
    totals = defaultdict(Counter)
    groups = defaultdict(lambda: defaultdict(set))
    for row in rows:
        case = cases[row['image']]
        factor = int(row['factor'])
        total = totals[factor]
        total['images'] += 1
        if not case['evaluable']:
            total['excluded_images'] += 1
            assert row['evaluable'] == 'False'
            assert all(row[v + '_' + t] == '' for v in ('base', 'dev') for t in ('tp', 'fp', 'fn', 'tn'))
            continue
        assert row['evaluable'] == 'True'
        total['evaluated_images'] += 1
        expected = set(case['expected'])
        total['targets'] += len(expected)
        found = {}
        for version in ('base', 'dev'):
            decoded = results[row['image'], factor, version]['values']
            found[version] = {key(v) for v in decoded}
            assert decoded == json.loads(row[version + '_raw_values'])
            assert found[version] == set(json.loads(row[version + '_values']))
            counts = dict(tp=len(expected & found[version]), fp=len(found[version] - expected),
                          fn=len(expected - found[version]), tn=int(not expected and not found[version]))
            for kind, count in counts.items():
                assert int(row[version + '_' + kind]) == count
                total[version + '_' + kind] += count
        for kind, values in dict(lost_tp=(expected & found['base']) - found['dev'],
                                 added_tp=(expected & found['dev']) - found['base'],
                                 removed_fp=found['base'] - expected - found['dev'],
                                 added_fp=found['dev'] - expected - found['base']).items():
            assert set(json.loads(row[kind])) == values
            total[kind] += len(values)
        if int(row['dev_fp']):
            groups[factor]['all'].add(row['image'])
            groups[factor]['mixed' if int(row['dev_tp']) else 'only'].add(row['image'])
    for row in read_csv(folder / 'summary.csv'):
        for field in set(row) - {'dataset', 'factor'}:
            assert int(row[field] or 0) == totals[int(row['factor'])][field], field
    phases = defaultdict(Counter)
    for r in raw:
        if r['version'] != 'dev':
            continue
        case = cases[r['image']]
        attrs = case['source_attributes']
        truth = {str(a.get('String', '')).strip() for a in attrs
                 if a.get('Type') in {'EAN13', 'EAN8', 'UPCA', 'UPCS', 'UPCE'}}
        if truth.isdisjoint({'', '-1', '^', '?'}):
            phases[r['factor']]['old'] += len(set(r['values']) - truth)
        if case['evaluable']:
            phases[r['factor']]['coverage'] += len(set(r['values']) - truth)
            phases[r['factor']]['equivalent'] += len({key(v) for v in r['values']} - {key(v) for v in truth})
    assert dict(phases[2]) == dict(old=562, coverage=302, equivalent=39)
    assert dict(phases[3]) == dict(old=543, coverage=289, equivalent=31)
    assert [len(groups[f]['all']) for f in (2, 3)] == [39, 31]
    assert [len(groups[f]['mixed']) for f in (2, 3)] == [16, 13]
    assert [len(groups[f]['only']) for f in (2, 3)] == [23, 18]
    assert len(groups[2]['all'] | groups[3]['all']) == 48
    assert len(groups[2]['mixed'] | groups[3]['mixed']) == 22
    print('Verified: 8748 images, 34992 decoder records, 8122 scored images, 626 excluded; all scores, correction stages and file hashes match.')


if __name__ == '__main__':
    verify(Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent)
