import re,concurrent.futures,urllib.request,urllib.error,sys,time
from pathlib import Path
from urllib.parse import urlsplit
files=list(Path('.').glob('*.md'))+list(Path('datasets').glob('*/README.md'))+list(Path('notebooks').glob('*.md'))+list(Path('design').glob('*.bib'))+list(Path('student').glob('*.html'))+list(Path('student').glob('module*/*chapter.html'))
urls=set()
for f in files:
 text=f.read_text()
 for u in re.findall(r'(?:\]\(|href="|(?:url|URL)\s*=\s*\{)(https?://[^" \n\)}<>]+)',text):
  u=u.split('#')[0].replace('&amp;','&')
  if urlsplit(u).hostname in ('doi.org','dx.doi.org','pubmed.ncbi.nlm.nih.gov','www.ncbi.nlm.nih.gov','www.ebi.ac.uk','bioconductor.org','www.uniprot.org','www.rcsb.org','www.r-project.org','blast.ncbi.nlm.nih.gov','cran.r-project.org','www.nature.com','www.science.org','www.genome.jp','www.ensembl.org','www.ncbi.nlm.nih.gov','academic.oup.com','genome.ucsc.edu','www.genome.gov','www.bioconductor.org','www.pnas.org','www.cell.com','www.genetics.org','www.ensembl.org','www.pdb.org','www.ncbi.nlm.nih.gov','ftp.ncbi.nlm.nih.gov'):urls.add(u)
 for doi in re.findall(r'(?i)doi\s*=\s*\{(10\.[^}\s]+)\}',text):urls.add('https://doi.org/'+doi)
def check(u):
 url=u
 if 'doi.org/' in u: url='https://doi.org/api/handles/'+u.split('doi.org/')[1]
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'CourseReferenceCheck/1.0'}),timeout=12) as reply:
   data=reply.read(600)
   if 'api/handles/' in url and b'"responseCode":1,' not in data.replace(b' ',b''):return (u,'check DOI')
 except Exception as e:return (u,str(e)[:60])
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 failures=list(filter(None,pool.map(check,sorted(urls))))
for u,e in failures:print('REVIEW',u,e)
print('RESULT references',len(urls),'unconfirmed',len(failures))
