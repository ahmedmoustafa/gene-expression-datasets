# Audit the COVID-19 labels and the TPM transformation against the original GEO supplement.
args = commandArgs(TRUE)
stopifnot(length(args)>=1)
d = read.csv("curated/covid19_samples.csv")
x = readRDS("curated/covid19.rds")$expression
lines = readLines(gzfile(file.path(args[1],"GSE157103_series_matrix.txt.gz")))
getrow = function(prefix){
  hit = lines[startsWith(lines,prefix)]
  stopifnot(length(hit)==1)
  gsub('"','',strsplit(hit,"\t")[[1]][-1])
}
idx = match(d$accession,getrow("!Sample_geo_accession"))
status = getrow('!Sample_characteristics_ch1\t"disease state:')[idx]
icu = getrow('!Sample_characteristics_ch1\t"icu:')[idx]
stopifnot(!anyNA(idx),identical(status,ifelse(d$group=="COVID","disease state: COVID-19","disease state: non-COVID-19")),
          identical(icu,ifelse(d$severity=="ICU","icu: yes","icu: no")))
tpm = as.matrix(read.delim(file.path(args[1],"GSE157103_genes.tpm.tsv.gz"),row.names=1,check.names=FALSE))
stopifnot(identical(colnames(x),d$id),max(abs(log2(1+tpm[rownames(x),d$id])-x))<1e-12)
print(table(d$severity,d$group))
cat("COVID-19 labels and the TPM transformation agree with the GEO supplement\n")
