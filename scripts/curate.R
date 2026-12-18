# Run after fetch_geo.py and verify_geo.R. Use only the hash-verified cache.
args=commandArgs(TRUE)
stopifnot(length(args)==3)
src=args[1]
geo=args[2]
out=args[3]
dir.create(out,recursive=TRUE,showWarnings=FALSE)
source("scripts/analysis_view.R")
map=read.delim("provenance/geo_samples.tsv")
platform=c(cell_cycle=59,hdac1=81,leukemia=80,african_apes=8300,primates_diet=1261,
           breast_cancer=571,parkinsons=571,cognitive_aging=341,covid19=24676,
           huntingtons=570,medulloblastoma=570,irf6=1261)
scales=c(cell_cycle="signed log ratio",hdac1="linear",leukemia="within-array z score",
         african_apes="linear",primates_diet="log2 RMA",breast_cancer="log2",parkinsons="log2",
         cognitive_aging="linear",covid19="log2(TPM + 1)",huntingtons="log2",medulloblastoma="natural log",irf6="linear")
readlines=function(file){
 con=gzfile(file.path(src,file),"rt")
 on.exit(close(con))
 readLines(con,n=if(file=="GPL59_family.soft.gz")8000 else -1)
}
annotation=function(k,ids,gpl){
 symbol=gene_id=rep(NA_character_,length(ids))
 if(k=="cell_cycle"){
   a=readlines("GPL59_family.soft.gz")
   g=read.delim(text=a[(grep("^!platform_table_begin",a)+1):(grep("^!platform_table_end",a)-1)],quote="",fill=TRUE)
   symbol=g$GENE_NAME[match(ids,g$ORF)]
 }else if(k=="covid19"){
   symbol=ids
 }else{
   a=readlines(paste0(gpl,".annot.gz"))
   h=grep("^ID\t",a)
   stopifnot(length(h)==1)
   g=read.delim(text=a[h:(grep("^!platform_table_end",a,ignore.case=TRUE)-1)],quote="",fill=TRUE,
     colClasses=c(rep("character",4),rep("NULL",length(strsplit(a[h],"\t")[[1]])-4)))
   i=match(ids,g$ID)
   stopifnot(!anyDuplicated(g$ID),mean(!is.na(i))>.95)
   symbol=g$Gene.symbol[i]
   gene_id=g$Gene.ID[i]
 }
 symbol[symbol==""]=NA
 gene_id[gene_id==""]=NA
 data.frame(id=ids,symbol=symbol,gene_id=gene_id,ambiguous=grepl("///",symbol)|grepl("///",gene_id))
}
golub=function(){
 file="golubEsets/data/Golub_Train.rda"
 utils::untar(file.path(src,"golubEsets_1.56.0.tar.gz"),files=file,exdir=tempdir())
 e=new.env()
 load(file.path(tempdir(),file),envir=e)
 a=attr(e$Golub_Train,"assayData")$exprs
 p=attr(attr(e$Golub_Train,"phenoData"),"data")
 old=as.matrix(read.delim("datasets/leukemia/leukemia.tsv",row.names=1,check.names=FALSE))
 i=match(as.character(1:38),colnames(a))
 stopifnot(!anyNA(i),identical(rownames(p),colnames(a)),setequal(rownames(a),rownames(old)),
           identical(as.character(p$ALL.AML[i]),sub("[.].*","",colnames(old))))
 z=scale(log2(pmin(pmax(a[rownames(old),i],100),16000)))
 stopifnot(max(abs(z-old))<1e-10,max(abs(colMeans(z)))<1e-10,max(abs(apply(z,2,sd)-1))<1e-10)
 colnames(z)=colnames(old)
 z
}
build=function(k){
 message(k)
 m=map[map$dataset==k,]
 x=if(k=="leukemia")golub() else readRDS(file.path(geo,paste0(k,".rds")))
 if(k!="leukemia")stopifnot(identical(m$sample,colnames(x)))
 ids=colnames(x)
 d=data.frame(id=ids,accession=if(k=="leukemia")as.character(1:38) else m$accession,
              group=sub("[._]?[0-9]+$","",ids))
 if(k=="cell_cycle"){
   d$group="elutriation"
   d$hours=as.numeric(sub("T","",ids))
   d$position=seq_along(ids)
   stopifnot(all(d$hours==(0:13)/2))
   # Use the deposited value for each uniquely mapped complete ORF, even on disagreement.
   dif=readLines(file.path(geo,"cell_cycle_discordant_features.txt"))
   stopifnot(identical(dif,readLines("provenance/cell_cycle_discordant_features.txt")))
   old=as.matrix(read.delim("datasets/cell_cycle/cell_cycle.tsv",row.names=1,check.names=FALSE))
   write.csv(data.frame(id=dif,old[dif,],x[dif,],check.names=TRUE),file.path(out,"cell_cycle_source_comparison.csv"),row.names=FALSE)
   writeLines(setdiff(rownames(old),rownames(x)),file.path(out,"cell_cycle_excluded_features.txt"))
 }
 if(k=="huntingtons")d$group=read.csv("datasets/huntingtons/huntingtons_sample_key.csv")$condition
 if(k=="primates_diet"){
   d$group=sub("[12][.][123]$","",ids)
   d$batch=factor(substr(ids,nchar(ids)-2,nchar(ids)-2))
   d$replicate=as.integer(sub(".*[.]","",ids))
   stopifnot(all(table(d$group,d$batch)==3))
 }
 if(k=="covid19"){
   a=read.csv("datasets/covid19/covid19_metadata.csv",na.strings=c("NA",""))
   a=a[match(ids,a$sample),]
   stopifnot(identical(d$accession,a$accession))
   d$group=a$condition
   d=cbind(d,a[c("age","sex","severity")])
   x=x[rowSums(x!=0)>0,]
   stopifnot(nrow(x)==18318)
 }
 v=analysis_view(x)
 if(k=="african_apes")stopifnot(identical(v$repeated,"Human3"),identical(x[,"Human2"],x[,"Human3"])) else stopifnot(!length(v$repeated))
 d=d[match(v$retained,d$id),]
 y=v$expression
 gpl=paste0("GPL",platform[[k]])
 features=annotation(k,rownames(y),gpl)
 stopifnot(!anyDuplicated(d$accession),!anyNA(d$group),identical(d$id,colnames(y)),identical(features$id,rownames(y)))
 bundle=list(study=k,version="2026-12-18.1",source=if(k=="leukemia")"golubEsets 1.56.0" else unique(m$series),
   platform=gpl,scale=scales[[k]],expression=y,samples=d,features=features)
 file=file.path(out,paste0(k,".rds"))
 saveRDS(bundle,file,version=3,compress=if(k=="medulloblastoma") "xz" else "gzip")
 stopifnot(identical(bundle,readRDS(file)))
 write.csv(d,file.path(out,paste0(k,"_samples.csv")),row.names=FALSE)
 data.frame(study=k,source=bundle$source,platform=gpl,scale=bundle$scale,rows=nrow(y),samples=ncol(y),
            controls=length(v$controls),duplicates=length(v$repeated),no_symbol=sum(is.na(features$symbol)),ambiguous=sum(features$ambiguous))
}
write.csv(do.call(rbind,lapply(names(platform),build)),file.path(out,"supplied_inventory.csv"),row.names=FALSE)
