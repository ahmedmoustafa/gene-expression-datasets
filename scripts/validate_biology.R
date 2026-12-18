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
# One two-sided, equal-variance t test per feature, as ordinary least squares on
# an indicator of the first group. With two groups this equals the nested F test.
d$target_indicator = as.numeric(d$group==target[1])
design = model.matrix(~target_indicator,d)
stopifnot(qr(design)$rank==ncol(design),colnames(design)[2]=="target_indicator")
fit = lm.fit(design,t(y))
df = nrow(design)-ncol(design)
sigma2 = colSums(fit$residuals^2)/df
se = sqrt(sigma2*solve(crossprod(design))[2,2])
usable = sigma2>1e-18/df & is.finite(se)
effect = fit$coefficients[2,]
p = rep(NA_real_,nrow(y))
p[usable] = 2*pt(-abs(effect[usable]/se[usable]),df)
q = p.adjust(p,"BH")
# Verify the signed effects independently as differences of group means.
reference = rowMeans(y[,d$group==target[1],drop=FALSE])-rowMeans(y[,d$group==target[2],drop=FALSE])
stopifnot(max(abs(reference-effect))<1e-10)
groups = data.frame(study=k,n=nrow(d),groups=length(unique(d$group)),tested=sum(usable),
                    raw_hits=sum(p[usable]<.05),bh_hits=sum(q[usable]<=.05),
                    bonferroni_hits=sum(p.adjust(p,"bonferroni")[usable]<=.05),flags=length(flagged))
j = which(a$features$symbol %in% target[-(1:2)])
stopifnot(length(j)==4)
markers = data.frame(study=k,contrast=paste(target[1:2],collapse="-"),n=nrow(d),symbol=a$features$symbol[j],
                     id=rownames(y)[j],effect=as.numeric(effect[j]),p=p[j],contrast_q=q[j])
save_table = function(x,name) write.table(x,file.path(dest,paste0("validation_",name,".tsv")),sep="\t",quote=FALSE,row.names=FALSE,na="NA")
save_table(groups,"groups")
save_table(markers,"markers")
