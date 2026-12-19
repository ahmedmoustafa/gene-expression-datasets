import nbformat,tempfile,shutil
from nbclient import NotebookClient
from pathlib import Path
for lang,kernel in [('r','ir'),('python','python3')]:
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy('analysis/irf6_analysis.zip',tmp)
        book=nbformat.read('notebooks/irf6_analysis_'+lang+'.ipynb',4)
        def shape(cell):
            return [ ('image' if 'image/png' in o.get('data',{}) else 'text') for o in cell.outputs if not (o.output_type=='stream' and o.name=='stderr')]
        before=[shape(c) for c in book.cells if c.cell_type=='code']
        NotebookClient(book,kernel_name=kernel,timeout=200,allow_errors=False,resources={'metadata':{'path':tmp}}).execute()
        after=[shape(c) for c in book.cells if c.cell_type=='code']
        print('RESULT',lang,len(after),'code cells',sum(x.count('image') for x in after),'plots',flush=True)
        for i,(a,b) in enumerate(zip(before,after)):
            if a!=b:print('OUTPUT TYPES',lang,i+1,a,b)
        assert len(after)==19 and all(after)
        assert sum(x.count('image') for x in after)==sum(x.count('image') for x in before)
