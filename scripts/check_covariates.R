# Sensitivity to age and recorded sex. Emit only study-level statistics.
args=commandArgs(TRUE)
stopifnot(length(args)>=1)
dest=if(length(args)>1)args[2] else "validation"
q=read.delim("qc/qc_samples.tsv")
result=list()
for(k in c("huntingtons","medulloblastoma")){
  a=readRDS(file.path("curated",paste0(k,".rds")))
  d=a$samples
  lines=readLines(gzfile(file.path(args[1],paste0(a$source,"_series_matrix.txt.gz"))))
  fields=function(key){
    z=lines[startsWith(lines,key)]
    stopifnot(length(z)==1)
    gsub('"','',strsplit(z,"\t")[[1]][-1])
  }
  i=match(d$accession,fields("!Sample_geo_accession"))
  stopifnot(!anyNA(i))
  field=function(key)fields(paste0('!Sample_characteristics_ch1\t"',key))[i]
  if(k=="huntingtons"){
    z=field("Sample Group:")
    age=as.numeric(sub(".*Age: ([0-9]+).*","\\1",z))
    sex=sub(".*Gender: ([^;]+).*","\\1",z)
  }else{
    z=field("age:")
    age=as.numeric(sub("age: ([0-9]+)yrs.*","\\1",z))+as.numeric(sub(".*yrs ([0-9]+)mos","\\1",z))/12
    sex=field("Sex:")
  }
  stopifnot(all(is.finite(age)),length(unique(sex))==2)
  g=factor(d$group)
  base=model.matrix(~age+sex)
  full=model.matrix(~age+sex+g)
  stopifnot(qr(full)$rank==ncol(full))
  rss=function(x,v)colSums(lm.fit(x,v)$residuals^2)
  y=t(a$expression)
  df=nrow(y)-ncol(full)
  n=nlevels(g)-1
  b=rss(full,y)
  ok=b>1e-18
  f=(rss(base,y)[ok]-b[ok])/n/(b[ok]/df)
  pcs=as.matrix(q[q$study==k,c("pc1","pc2")])
  stopifnot(identical(q$id[q$study==k],d$id))
  partial=1-rss(full,pcs)/rss(model.matrix(~g),pcs)
  result[[k]]=data.frame(study=k,n=nrow(y),adjusted_hits=sum(p.adjust(pf(f,n,df,lower.tail=FALSE),"BH")<=.05),
    pc1_partial_r2=partial[1],pc2_partial_r2=partial[2])
}
write.table(do.call(rbind,result),file.path(dest,"validation_covariates.tsv"),sep="\t",quote=FALSE,row.names=FALSE)
