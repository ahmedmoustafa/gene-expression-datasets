# Export the output of curate.R without changing measurement precision.
args=commandArgs(TRUE)
stopifnot(length(args)==2)
out=args[2]
dir.create(out,recursive=TRUE,showWarnings=FALSE)
for (k in read.csv(file.path(args[1],"supplied_inventory.csv"))$study) {
  a=readRDS(file.path(args[1],paste0(k,".rds")))
  path=file.path(out,k)
  dir.create(path,showWarnings=FALSE)
  stopifnot(a$study==k,identical(a$samples$id,colnames(a$expression)),
            identical(a$features$id,rownames(a$expression)),all(is.finite(a$expression)))
  for (field in c("samples","features")) {
    d=a[[field]]
    stopifnot(!any(grepl("[\t\r\n]",unlist(lapply(d,as.character)))))
    write.table(d,file.path(path,paste0(field,".tsv")),quote=FALSE,sep="\t",row.names=FALSE,na="",fileEncoding="UTF-8")
  }
  # Temporary doubles are converted to portable shortest round-trip decimals in Python.
  writeBin(as.double(t(a$expression)),file.path(path,"values.bin"),size=8,endian="little")
}
