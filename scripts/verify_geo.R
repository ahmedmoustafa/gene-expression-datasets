# Run in the dataset repository. Use a separate folder for the downloaded files.
args=commandArgs(TRUE)
stopifnot(length(args)==2)
src=args[1]
out=args[2]
dir.create(out,recursive=TRUE,showWarnings=FALSE)
plan=read.delim("provenance/geo_samples.tsv",stringsAsFactors=FALSE)
field=function(lines,key){
  s=grep(paste0("^!Sample_",key,"\t"),lines,value=TRUE)[1]
  gsub('"','',strsplit(s,"\t")[[1]][-1])
}
report=list()
for(k in unique(plan$dataset)){
 m=plan[plan$dataset==k,]
 s=unique(m$series)
 stopifnot(length(s)==1,!anyDuplicated(m$accession))
 f=file.path(src,paste0(s,"_series_matrix.txt.gz"))
 l=readLines(gzfile(f))
 gsm=field(l,"geo_accession")
 title=field(l,"title")
 idx=match(m$accession,gsm)
 stopifnot(!anyNA(idx),!anyDuplicated(gsm))
 dir=file.path("datasets",k)
 x=as.matrix(read.delim(file.path(dir,paste0(k,".tsv")),row.names=1,check.names=FALSE))
 if(k=="huntingtons"){
   key=read.csv(file.path(dir,"huntingtons_sample_key.csv"))
   stopifnot(identical(key$condition,colnames(x)))
   colnames(x)=key$accession
 }
 stopifnot(identical(colnames(x),m$sample))
 if(k=="covid19"){
   key=read.csv(file.path(dir,"covid19_metadata.csv"))
   key=key[match(m$sample,key$sample),]
   stopifnot(identical(key$accession,m$accession),identical(key$sample_id,title[idx]))
   mat=as.matrix(read.delim(file.path(src,"GSE157103_genes.tpm.tsv.gz"),row.names=1,check.names=FALSE))
   y=log2(1+mat[,m$sample])
 }else{
   z=read.delim(text=l[(grep("^!series_matrix_table_begin",l)+1):(grep("^!series_matrix_table_end",l)-1)],check.names=FALSE,na.strings=c("null","NA",""))
   mat=as.matrix(z[,-1])
   rownames(mat)=z[[1]]
   stopifnot(identical(colnames(mat),gsm))
   y=mat[,idx,drop=FALSE]
 }
 if(k=="medulloblastoma"){
   groups=sub("^subgroup: ","",field(l,"characteristics_ch1"))
   stopifnot(all(groups[idx]==sub("_.*","",m$sample)),identical(sort(groups[-idx]),c("SHH OUTLIER","U","U")))
 }
 if(k=="african_apes"){
   stopifnot(identical(mat[,"GSM6348"],mat[,"GSM6349"]),all(idx==seq_len(39)))
   stopifnot(all(grepl("regrowth|50%",title[-idx])))
 }
 if(k=="primates_diet"){
   stopifnot(identical(paste0("Mouse_Liver_",sub("([12])[.]([123])$","__Batch_\\1__replicate_\\2",m$sample)),title[idx]))
 }
 colnames(y)=m$sample
 if(k=="cell_cycle"){
   stopifnot(identical(sub(".*Time(.*)hrs","T\\1",title[idx]),m$sample))
   a=readLines(gzfile(file.path(src,"GPL59_family.soft.gz")),n=8000)
   g=read.delim(text=a[(grep("^!platform_table_begin",a)+1):(grep("^!platform_table_end",a)-1)],quote="",fill=TRUE)
   orf=g$ORF[match(rownames(y),g$ID)]
   keep=orf %in% rownames(x) & !duplicated(orf) & !duplicated(orf,fromLast=TRUE) & complete.cases(y)
   y=y[keep,]
   rownames(y)=orf[keep]
   exact=rowSums(x[rownames(y),]!=y)==0
   stopifnot(length(exact)==4830,sum(exact)==4820,exact["YPR119W"])
   writeLines(names(exact)[!exact],file.path(out,"cell_cycle_discordant_features.txt"))
   status="unique complete ORFs only"
 }else{
   stopifnot(all(rownames(x)%in%rownames(y)),!anyDuplicated(rownames(y)),all(is.finite(y)))
   w=y[rownames(x),]
   if(k=="primates_diet")w=ceiling(2^w)
   if(k=="covid19")w=round(w,4)
   exact=rowSums(w!=x)==0
   stopifnot(all(exact))
   status=switch(k,primates_diet="ceiling(2^RMA)",covid19="round(log2(1+TPM),4)",african_apes="primary subset with duplicate",medulloblastoma="classified subset","exact")
 }
 # Original numeric precision in R, separate from the archived files.
 saveRDS(y,file.path(out,paste0(k,".rds")))
 report[[k]]=data.frame(dataset=k,series=s,source_rows=nrow(mat),source_samples=ncol(mat),
   compared_rows=length(exact),exact_rows=sum(exact),compared_samples=ncol(x),rule=status)
 print(report[[k]])
}
write.csv(do.call(rbind,report),file.path(out,"geo_comparison.csv"),row.names=FALSE)
