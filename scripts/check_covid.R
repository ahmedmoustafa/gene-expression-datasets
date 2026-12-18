# Audit labels and alternative contrasts against the original GEO supplement.
args = commandArgs(TRUE)
stopifnot(length(args)>=1)
out = if(length(args)>1)args[2] else "validation"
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
m = read.delim(file.path(out,"validation_markers.tsv"))
m = m[m$study=="covid19"&m$omit=="",]
stopifnot(nrow(m)==9)
diff_means = function(a,b)rowMeans(x[m$id,a])-rowMeans(x[m$id,b])
positive = d$group=="COVID"
critical = d$severity=="ICU"
result = data.frame(symbol=m$id,adjusted=m$effect,unadjusted=diff_means(positive,!positive),
 ICU=diff_means(positive&critical,!positive&critical),
 nonICU=diff_means(positive&!critical,!positive&!critical),
 ICU_minus_nonICU_among_cases=diff_means(positive&critical,positive&!critical),
 raw_TPM_difference=rowMeans(tpm[m$id,d$id[positive]])-rowMeans(tpm[m$id,d$id[!positive]]))
write.table(result,file.path(out,"validation_covid.tsv"),quote=FALSE,row.names=FALSE,sep="\t")
print(table(d$severity,d$group))
print(colSums(result[,-1]>0))
