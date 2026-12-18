# From the repository root, after validating the input hashes.
source("scripts/analysis_view.R")
expected = read.csv("provenance/archived_analysis_views.csv", stringsAsFactors=FALSE)
stopifnot(nrow(expected)==11, !anyDuplicated(expected$dataset))
for(i in seq_len(nrow(expected))){
  r=expected[i,]
  k=r$dataset
  f=file.path("datasets",k,paste0(k,".tsv"))
  d=read.delim(f,check.names=FALSE,quote="",comment.char="")
  x=as.matrix(d[,-1])
  rownames(x)=d[[1]]
  colnames(x)=names(d)[-1]
  if(k=="huntingtons"){
    key=read.csv("datasets/huntingtons/huntingtons_sample_key.csv")
    stopifnot(identical(key$column_index,seq_len(ncol(x))),identical(key$condition,colnames(x)))
    colnames(x)=key$accession
  }
  v=analysis_view(x)
  stopifnot(nrow(x)==r$rows,ncol(x)==r$columns,length(v$controls)==r$controls,
            length(v$repeated)==r$duplicates,nrow(v$expression)==r$output_rows,
            ncol(v$expression)==r$output_columns,
            identical(v$expression,x[!startsWith(toupper(rownames(x)),"AFFX"),colnames(x)!="Human3",drop=FALSE]))
  if(k=="african_apes")stopifnot(identical(v$repeated,"Human3"),identical(x[,"Human2"],x[,"Human3"]))
  print(k)
}
