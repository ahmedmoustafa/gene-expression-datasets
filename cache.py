import csv,concurrent.futures,urllib.request,hashlib
from pathlib import Path
cache=Path('../source-cache')
cache.mkdir(exist_ok=True)
rows=list(csv.reader(open('provenance/geo_files.tsv'),delimiter='\t'))[1:]+list(csv.reader(open('provenance/curation_inputs.csv')))[1:]
def get(row):
 name,sha,url=row
 if not url.startswith('https://ftp.ncbi.nlm.nih.gov/geo/'):return
 try:
  with urllib.request.urlopen(url,timeout=90) as r:data=r.read()
 except Exception:return
 assert hashlib.sha256(data).hexdigest()==sha
 (cache/name).write_bytes(data)
with concurrent.futures.ThreadPoolExecutor(3) as pool:list(pool.map(get,rows))