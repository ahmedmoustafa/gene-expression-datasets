# Run in the dataset repository. Optionally compare a fresh rebuild.
args=commandArgs(TRUE)
stopifnot(length(args)<=1)
inventory=read.csv("curated/supplied_inventory.csv")
stopifnot(nrow(inventory)==12,!anyDuplicated(inventory$study))
for(j in seq_len(nrow(inventory))){
 r=inventory[j,]
 k=r$study
 name=paste0(k,".rds")
 a=readRDS(file.path("curated",name))
 x=a$expression
 d=a$samples
 f=a$features
 stopifnot(a$study==k,a$version=="2026-12-18.1",a$scale==r$scale,a$source==r$source,
   a$platform==r$platform,nrow(x)==r$rows,ncol(x)==r$samples,all(is.finite(x)),
   identical(d$id,colnames(x)),identical(f$id,rownames(x)),!anyDuplicated(d$id),
   !anyDuplicated(d$accession),!anyDuplicated(f$id),!anyNA(d$group),
   !any(grepl("^AFFX",f$id,ignore.case=TRUE)),!anyDuplicated(as.data.frame(t(x))),
   sum(is.na(f$symbol))==r$no_symbol,sum(f$ambiguous)==r$ambiguous)
 if(length(args))stopifnot(isTRUE(all.equal(a,readRDS(file.path(args[1],name)),tolerance=1e-12)))
 if(k=="african_apes")stopifnot("Human2" %in% d$id,!"Human3" %in% d$id)
 if(k=="cell_cycle")stopifnot(all(d$hours==(0:13)/2),all(readLines("provenance/cell_cycle_discordant_features.txt") %in% f$id))
 if(k=="covid19")stopifnot(sum(!is.na(d$age)&d$sex %in% c("male","female"))==124)
 print(k)
}
