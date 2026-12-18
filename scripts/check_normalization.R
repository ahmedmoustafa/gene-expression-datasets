# Run after reproduce.py with the regenerated GEO matrices as the argument.
args = commandArgs(TRUE)
stopifnot(length(args)==1)
geo = function(k) readRDS(file.path(args[1],paste0(k,".rds")))
trimmed = function(x) range(apply(x,2,mean,trim=.02))
for (k in c("hdac1","cognitive_aging","irf6","african_apes")) {
  v = trimmed(geo(k))
  cat(k,"2% trimmed means",sprintf("%.5f",v),"\n")
  target = c(hdac1=500,cognitive_aging=500,irf6=1500)
  if (k %in% names(target)) stopifnot(max(abs(v-target[[k]]))<1)
}
m = geo("medulloblastoma")
grid = function(y) mean(abs(y*10-round(y*10)) < .01)
cat("GSE37418 inverse log grid fractions",grid(exp(m)),grid(2^m),"\n")
stopifnot(grid(exp(m))>.95,grid(2^m)<.03)
q = read.delim("qc/qc_samples.tsv",check.names=FALSE)
stopifnot(nrow(q)==481,!anyDuplicated(q[c("study","id")]))
for (k in unique(q$study)) {
  a = readRDS(file.path("curated",paste0(k,".rds")))
  rows = q[q$study==k,]
  stopifnot(identical(rows$id,a$samples$id),identical(rows$group,a$samples$group))
  x = a$expression
  y = switch(k,hdac1=,irf6=,african_apes=log2(x),cognitive_aging=log2(1+x),
             medulloblastoma=x/log(2),x)
  r = cor(y)
  diag(r) = NA
  stopifnot(max(abs(rows$median-apply(y,2,median)))<1e-7,
            max(abs(rows$iqr-apply(y,2,IQR)))<1e-7,
            max(abs(rows$median_r-apply(r,2,median,na.rm=TRUE)))<1e-7)
  if (k=="african_apes") {
    offsets = tapply(rows$median,rows$group,mean)
    cat("Bonobo minus Human shift after median centering",offsets["Human"]-offsets["Bonobo"],"\n")
    cat("Fraction equal to 100",range(colMeans(x==100)),"\n")
  }
  if (k=="primates_diet") cat("PC1 variance explained by batch",summary(lm(rows$pc1~factor(a$samples$batch)))$r.squared,"\n")
  if (k=="covid19") cat("Zero fraction",range(colMeans(x==0)),"\n")
}
