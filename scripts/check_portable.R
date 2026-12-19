path=commandArgs(TRUE)[1]
k=basename(path)
args=commandArgs(TRUE)
objects=if(length(args)==2) args[2] else "curated"
a=readRDS(file.path(objects,paste0(k,".rds")))
tab=function(file,types="character")read.delim(file.path(path,file),quote="",check.names=FALSE,
    colClasses=types,na.strings="",stringsAsFactors=FALSE)
for(field in c("samples","features")){
  d=tab(paste0(field,".tsv"))
  old=a[[field]]
  stopifnot(identical(names(old),names(d)))
  for(name in names(old))stopifnot(identical(as.character(old[[name]]),d[[name]]))
}
d=tab("expression.tsv.gz",c("character",rep("numeric",ncol(a$expression))))
x=as.matrix(d[-1])
rownames(x)=d$id
py=matrix(readBin(file.path(path,"python.bin"),double(),n=length(x),size=8,endian="little"),nrow=nrow(x),byrow=TRUE)
stopifnot(identical(dimnames(x),dimnames(a$expression)),all(is.finite(x)),
          all(py==a$expression),max(abs(x-py))<1e-14)
cat(k,nrow(x),ncol(x),max(abs(x-py)),"\n")
