# Run from the repository root with base R. Only released data are used.
# The collection publishes worked results for one study, IRF6. The other studies
# are supplied without results so that they can be used for exercises and projects.
source("scripts/analysis.R")
qc = read.delim("qc/qc_samples.tsv",colClasses="character",quote="")
out = commandArgs(TRUE)
dest = if(length(out)) out[1] else "validation"
dir.create(dest,recursive=TRUE,showWarnings=FALSE)
options(digits=10)
k = "irf6"
target = c("KO","WT","Lor","Irf6")
a = readRDS(file.path("curated",paste0(k,".rds")))
d = a$samples
y = prepare_expression(a$expression,k,a$scale)$values
s = qc[qc$study==k,]
stopifnot(identical(s$id,colnames(y)),identical(d$id,s$id),identical(sort(unique(d$group)),sort(target[1:2])))
flagged = s$id[nzchar(s$review)]
# One two-sided Welch t test per feature, the default of t.test, as in the notebook.
first = y[,d$group==target[1],drop=FALSE]
second = y[,d$group==target[2],drop=FALSE]
effect = rowMeans(first)-rowMeans(second)
test = function(i,...) t.test(first[i,],second[i,],...)$p.value
p = sapply(seq_len(nrow(y)),test)
q = p.adjust(p,"BH")
# The classical test with equal variances, reported for comparison only.
p_equal = sapply(seq_len(nrow(y)),test,var.equal=TRUE)
stopifnot(all(is.finite(p)),all(is.finite(p_equal)))
groups = data.frame(study=k,n=nrow(d),groups=length(unique(d$group)),tested=length(p),
                    raw_hits=sum(p<.05),bh_hits=sum(q<=.05),
                    bonferroni_hits=sum(p.adjust(p,"bonferroni")<=.05),
                    equal_variance_bh_hits=sum(p.adjust(p_equal,"BH")<=.05),flags=length(flagged))
j = which(a$features$symbol %in% target[-(1:2)])
stopifnot(length(j)==4)
markers = data.frame(study=k,contrast=paste(target[1:2],collapse="-"),n=nrow(d),symbol=a$features$symbol[j],
                     id=rownames(y)[j],effect=as.numeric(effect[j]),p=p[j],contrast_q=q[j])
save_table = function(x,name) write.table(x,file.path(dest,paste0("validation_",name,".tsv")),sep="\t",quote=FALSE,row.names=FALSE,na="NA")
save_table(groups,"groups")
save_table(markers,"markers")
