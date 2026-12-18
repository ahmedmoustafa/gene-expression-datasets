"""Run after git lfs pull. Verify the archived matrices using the standard library."""
from pathlib import Path
import csv
import hashlib
import math
import sys

if not __debug__:
    sys.exit("Validation requires Python without -O")
base = Path(__file__).resolve().parents[1]
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else None
def data(name, filename):
    return (folder or base / 'datasets' / name) / filename

with (base / 'provenance/archived_matrix_manifest.csv').open() as stream:
    for record in csv.DictReader(stream):
        name = record['dataset']
        path = data(name, name + '.tsv')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != record['sha256']:
            raise ValueError(f'{path}: wrong checksum. Check git lfs pull and the revision.')
        with path.open(encoding='utf-8-sig') as handle:
            rows = csv.reader(handle, delimiter='\t')
            header = next(rows)[1:]
            assert len(header) == int(record['columns']), name
            if name != 'huntingtons':
                assert len(set(header)) == len(header), name
            ids = set()
            zeros = 0
            for row in rows:
                assert row[0] and row[0] not in ids and len(row) == len(header)+1, name
                ids.add(row[0])
                values = list(map(float, row[1:]))
                assert all(map(math.isfinite, values)), name
                zeros += values.count(0)
                if name == 'african_apes':
                    assert values[header.index('Human2')] == values[header.index('Human3')]
            assert len(ids) == int(record['rows']), name
            if name == 'cognitive_aging':
                assert zeros == 3
            if name == 'huntingtons':
                key = data(name,'huntingtons_sample_key.csv')
                with key.open() as h:
                    samples = list(csv.DictReader(h))
                assert [s['condition'] for s in samples] == header
                assert [s['accession'] for s in samples] == [f'GSM{i}' for i in range(217766,217788)]
            if name in ('medulloblastoma','covid19'):
                f, sep, field = ('medulloblastoma_sample_sheet.tsv','\t','Sample') if name == 'medulloblastoma' else ('covid19_metadata.csv',',','sample')
                with data(name,f).open(encoding='utf-8-sig') as h:
                    metadata = list(csv.DictReader(h, delimiter=sep))
                assert sorted(s[field] for s in metadata) == sorted(header)
                if name == 'medulloblastoma':
                    assert all(s['Sample'].split('_')[0] == s['Condition'] for s in metadata)
                else:
                    assert sum(s['sex']=='unknown' for s in metadata)==1
                    assert sum(s['age'] in ('NA','') for s in metadata)==1
        print(name, len(ids), len(header), 'OK')
