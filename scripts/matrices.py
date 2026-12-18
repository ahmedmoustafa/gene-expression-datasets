"""Convert the staging data from export_tables.R to canonical UTF-8 TSV."""
import csv
import gzip
import struct
import sys
from pathlib import Path

def decimal(x):
    v = repr(x)
    return v[:-2] if v.endswith('.0') else v

def convert(path):
    with (path/'samples.tsv').open(encoding='utf8') as src:
        ids = [r['id'] for r in csv.DictReader(src, delimiter='\t')]
    row = struct.Struct('<' + str(len(ids)) + 'd')
    with (path/'values.bin').open('rb') as data, (path/'features.tsv').open(encoding='utf8') as features, \
            (path/'expression.tsv.gz').open('wb') as raw, gzip.GzipFile(filename='', mode='wb', fileobj=raw, mtime=0, compresslevel=6) as z:
        z.write(('id\t' + '\t'.join(ids) + '\n').encode())
        for f in csv.DictReader(features, delimiter='\t', quoting=csv.QUOTE_NONE):
            values = row.unpack(data.read(row.size))
            z.write((f['id'] + '\t' + '\t'.join(map(decimal,values)) + '\n').encode())
        if data.read(1):
            raise ValueError('Unexpected trailing data')
    print(path.name,(path/'expression.tsv.gz').stat().st_size,flush=True)

if __name__ == '__main__':
    for path in sorted(Path(sys.argv[1]).glob('*/values.bin'), key=lambda p:-p.stat().st_size):
        convert(path.parent)
