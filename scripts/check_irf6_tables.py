"""Independently verify displayed precision in the IRF6 worked tables."""
from pathlib import Path
import zipfile
import numpy as np
import pandas as pd
from scipy import stats

def read(edition,stem,table):
    with zipfile.ZipFile(Path(edition)/(stem+'.zip')) as z:
        with z.open(stem+'/'+table+'.tsv.gz') as f:
            return pd.read_csv(f,sep='\t',compression='gzip',index_col=0,float_precision='round_trip')

analysis=read('analysis','irf6_analysis','analysis')
raw=read('curated','irf6','expression')
assert list(analysis.columns)==list(raw.columns)==['KO1','KO2','KO3','WT1','WT2','WT3']
assert analysis.index.equals(raw.index) and analysis.shape==(45037,6)
x,y=analysis.to_numpy(),raw.to_numpy()
np.testing.assert_allclose(np.log2(y),x,rtol=0,atol=1e-13)
a,b=x[:,:3],x[:,3:]
difference=a.mean(axis=1)-b.mean(axis=1)
p=stats.ttest_ind(a,b,axis=1,equal_var=False).pvalue
q=stats.false_discovery_control(p)
assert (sum(p<.05),sum(q<=.05),sum(p*len(p)<=.05))==(5097,9,2)
assert (sum(abs(difference)>=1),sum((abs(difference)>=1)&(q<=.05)))==(6623,8)
lor=analysis.index.get_loc('1448745_s_at')
special={'Mean':y.mean(axis=0),'Median':np.median(y,axis=0),
         'Supplied intensity':y[lor],'Analysis value (log₂)':x[lor]}
count=0
for line in Path('irf6_worked_example.md').read_text().splitlines():
    if not line.startswith('| '):continue
    label,*cells=[s.strip() for s in line.strip('|').split('|')]
    if label.startswith('`') and '_at' in label:
        k=analysis.index.get_loc(label.split('`')[1])
        if len(cells)==4:
            assert cells.pop()==('Yes' if q[k]<=.05 else 'No')
            values=[difference[k],p[k],q[k]]
        elif len(cells)==8:
            values=[*x[k],difference[k],q[k]]
        else:values=x[k]
    elif label in special and cells[0]!='KO1':values=special[label]
    else:continue
    assert len(values)==len(cells)
    for entry,actual in zip(cells,values):
        places=len(entry.partition('.')[2])
        reported=float(entry.replace(',','').replace('−','-'))
        assert abs(reported-actual)<=.500001*10**(-places),(label,entry,actual)
        count+=1
assert count==79,count
print('RESULT',count,'tabulated values checked at displayed precision')
