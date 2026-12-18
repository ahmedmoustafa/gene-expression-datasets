"""Create descriptive within-study diagnostics from verified public ZIPs."""
from pathlib import Path
import csv
import hashlib
import json
import sys
import zipfile
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from analysis import prepare_expression

root = Path(__file__).resolve().parents[1]
base = root / "curated"
out = Path(sys.argv[1]) if len(sys.argv)>1 else root / "qc"
out.mkdir(parents=True, exist_ok=True)
plt.rcParams.update({"svg.fonttype":"none","svg.hashsalt":"expression","font.size":10,
                     "axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":"#8193a4",
                     "text.color":"#17324a","axes.labelcolor":"#17324a"})
palette = ["#006D77","#C85416","#4455AD","#A03471","#65810B","#823B16"]
summary, samples = [], []
# PCA scores, review flags and figures are published for the worked study only.
# The other studies are supplied without diagnostics that an exercise would ask for.
published = {"irf6"}


def screen(v, low=False):
    center = np.median(v)
    spread = 1.4826 * np.median(np.abs(v-center))
    if spread <= 1e-10:
        return np.zeros(len(v), dtype=bool)
    delta = center-v if low else np.abs(v-center)
    return delta > 3.5 * spread


def audit(m):
    k = m["study"]
    archive = base / m["archive"]
    if hashlib.sha256(archive.read_bytes()).hexdigest() != m["sha256"]:
        raise ValueError(k)
    with zipfile.ZipFile(archive) as z:
        with z.open(k+"/samples.tsv") as f:
            d = pd.read_csv(f, sep="\t", dtype=str, keep_default_na=False, quoting=csv.QUOTE_NONE)
        with z.open(k+"/expression.tsv.gz") as f:
            x = pd.read_csv(f, sep="\t", compression="gzip", dtype={"id":str},
                            float_precision="round_trip", quoting=csv.QUOTE_NONE).set_index("id")
    if x.shape != (m["rows"],m["samples"]) or x.columns.tolist() != d.id.tolist():
        raise ValueError(k)
    a = prepare_expression(x,k,m["scale"])
    y = a.values.to_numpy()
    n = y.shape[1]
    q = np.quantile(y,[.05,.25,.5,.75,.95],axis=0)
    med = q[2]
    iqr = q[3]-q[1]
    c = np.corrcoef(y.T)
    np.fill_diagonal(c,np.nan)
    rho = np.nanmedian(c,axis=0)
    if not np.isfinite(rho).all() or (iqr<=0).any():
        raise ValueError("Degenerate sample in "+k)
    flags = {"median":screen(med),"IQR":screen(iqr),"correlation":screen(rho,True)}
    reasons = [",".join(key for key,v in flags.items() if v[i]) for i in range(n)]
    z = y-y.mean(axis=1,keepdims=True)
    vals, vectors = np.linalg.eigh(z.T @ z)
    pc = vectors[:,::-1][:,:2] * np.sqrt(vals[::-1][:2])
    pc *= np.sign(pc[np.argmax(abs(pc),axis=0),np.arange(2)])
    pct = 100*vals[::-1][:2]/vals.sum()
    order = np.arange(1,n+1)
    show = k in published
    rows = pd.DataFrame(dict(study=k,position=order,id=d.id,accession=d.accession,group=d.group,
                             supplied_median=x.median().to_numpy(),zeros=(y==0).sum(axis=0),
                             p05=q[0],q1=q[1],median=med,q3=q[3],p95=q[4],iqr=iqr,
                             median_r=rho,pc1=pc[:,0] if show else np.nan,pc2=pc[:,1] if show else np.nan,
                             review=reasons if show else ""))
    samples.append(rows)
    summary.append(dict(study=k,version=m["version"],profiles=n,features=len(x),supplied=m["scale"],
                        rule=a.rule,units=a.scale,median_min=med.min(),median_max=med.max(),
                        iqr_min=iqr.min(),iqr_max=iqr.max(),r_min=rho.min(),r_max=rho.max(),
                        pc1_pct=pct[0] if show else np.nan,pc2_pct=pct[1] if show else np.nan,
                        review=str(sum(bool(v) for v in reasons)) if show else ""))
    if not show:
        return
    fig,(b,h,p) = plt.subplots(1,3,figsize=(13,4.3),gridspec_kw={"width_ratios":[1.25,1,1]})
    fig.subplots_adjust(left=.062,right=.98,top=.75,bottom=.24,wspace=.3)
    fig.text(.05,.91,m["title"],weight="bold",fontsize=16)
    fig.text(.05,.835,f"{n} profiles   /   {len(x):,} features   /   {a.scale}",fontsize=11)
    colors = dict(zip(d.group.unique(),palette))
    # A second recorded design factor, when present, sets the marker shape in the
    # PCA panel so that batch or severity is visible beside the group color.
    factor = next((name for name in ("batch","severity") if name in d.columns),None)
    levels = sorted(d[factor].unique()) if factor else [None]
    shapes = dict(zip(levels,("o","s","^","D")))
    for group,col in colors.items():
        idx = (d.group==group).to_numpy()
        pos = order[idx]
        b.vlines(pos,q[0,idx],q[4,idx],colors=col,lw=.7)
        b.bar(pos,iqr[idx],bottom=q[1,idx],width=.77,color=col,alpha=.85)
        b.hlines(med[idx],pos-.39,pos+.39,colors="white",lw=1)
        for level in levels:
            sub = idx if factor is None else idx & (d[factor]==level).to_numpy()
            p.scatter(*pc[sub].T,s=33,color=col,alpha=.85,marker=shapes[level],edgecolor="white",lw=.45,
                      label=group if level==levels[0] else None)
    mark = np.array([bool(r) for r in reasons])
    b.scatter(order[mark],q[4,mark],marker="v",s=22,color="#171324",zorder=5)
    p.scatter(*pc[mark].T,s=74,facecolor="none",edgecolor="#171324",lw=1)
    # Name each flagged profile where few enough are flagged to stay legible.
    if 0 < mark.sum() <= 4:
        for i in np.flatnonzero(mark):
            right = pc[i,0] > np.median(pc[:,0])
            p.annotate(d.id.iloc[i],pc[i],xytext=(-7 if right else 7,7),textcoords="offset points",
                       fontsize=8,ha="right" if right else "left")
    if factor:
        key = ", ".join(f"{'circle square triangle diamond'.split()[j]} = {factor} {level}" for j,level in enumerate(levels))
        fig.text(.98,.835,"PCA marker: "+key,fontsize=9,ha="right")
    b.set(xlim=(.3,n+.7),xlabel="Column in sample table",ylabel=a.scale)
    b.set_xticks(np.unique(np.linspace(1,n,min(n,6)).round().astype(int)))
    edges = np.linspace(y.min(),y.max(),101)
    densities = np.stack([np.histogram(col,edges,density=True)[0] for col in y.T])
    lo,mid,hi = np.quantile(densities,[0,.5,1],axis=0)
    centers = (edges[1:]+edges[:-1])/2
    h.fill_between(centers,lo,hi,color="#B8DFE1")
    h.plot(centers,mid,color=palette[0],lw=1.6)
    h.set(xlabel=a.scale,ylabel="Density",ylim=(0,None))
    p.set(xlabel=f"PC1 ({pct[0]:.1f}%)",ylabel=f"PC2 ({pct[1]:.1f}%)")
    p.margins(.12)
    for ax,title in zip((b,h,p),("A   Sample distributions","B   Density range and median","C   Sample PCA")):
        ax.set_title(title,loc="left",fontsize=11,fontweight="bold",pad=9)
        ax.set_axisbelow(True)
        ax.grid(axis="y",color="#e7edf2")
    fig.legend(*p.get_legend_handles_labels(),loc="lower center",frameon=False,ncol=len(colors),fontsize=9)
    fig.savefig(out/(k+"_qc.svg"),metadata={"Date":None})
    plt.close(fig)


for study in json.loads((base/"supplied_catalog.json").read_text(encoding="utf8")):
    audit(study)
for frame,name in [(pd.DataFrame(summary),"studies"),(pd.concat(samples),"samples")]:
    frame.to_csv(out/("qc_"+name+".tsv"),sep="\t",index=False,float_format="%.9g",lineterminator="\n")
