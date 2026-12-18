# Run from the repository root with base R. Only released data are used.
source("scripts/analysis.R")
qc = read.delim("qc/qc_samples.tsv",colClasses="character",quote="")
out = commandArgs(TRUE)
dest = if(length(out)) out[1] else "validation"
dir.create(dest,recursive=TRUE,showWarnings=FALSE)
options(digits=10)
results = markers = diagnostics = omissions = list()
targets = list(african_apes=c("Bonobo","Human","GPC3","TGFBI","PHYH"),
 breast_cancer=c("Ctrl","BRCA2","NFAT5","MRPS6","MID1IP1","YTHDF3","ELF1","STAT5A","IFI44L","RPL32"),
 hdac1=c("KO","WT","Peg3","Cdkn1a"),irf6=c("KO","WT","Lor"),huntingtons=c("HD","Ctrl","IER3"),
 cognitive_aging=c("M23","M3","Apoe"),leukemia=c("AML","ALL","CD33","MPO"),
 covid19=c("COVID","NONCOVID","PRTN3","LCN2","CD24","BPI","CTSG","DEFA1","DEFA4","MMP8","MPO"),
 medulloblastoma=c("SHH","WNT","GLI1"),parkinsons=c("PD","Ctrl","CBX5","TCF3","DOCK10","MAN1C1"))
# Nested models test all observed groups jointly, using residual sums of squares.
fit = function(y,d,k,adjust=TRUE) {
  covars = if(!adjust) NULL else switch(k,primates_diet="batch",covid19=c("age","sex","severity"),NULL)
  base = if(is.null(covars)) matrix(1,nrow(d),1) else model.matrix(reformulate(covars),d)
  full = cbind(base,model.matrix(~factor(group),d)[,-1,drop=FALSE])
  stopifnot(qr(full)$rank==ncol(full),nrow(full)>ncol(full))
  sse = function(x) colSums(lm.fit(x,t(y))$residuals^2)
  a = sse(base)
  b = sse(full)
  ok = b>1e-18 & is.finite(b)
  df = nrow(full)-ncol(full)
  f = (pmax(0,a[ok]-b[ok])/(ncol(full)-ncol(base)))/(b[ok]/df)
  p = pf(f,ncol(full)-ncol(base),df,lower.tail=FALSE)
  q = p.adjust(p,"BH")
  names(q) = rownames(y)[ok]
  list(q=q,hits=names(q)[q<=.05])
}
compare = function(a,b) {
  u = union(a$hits,b$hits)
  c(lost=length(setdiff(a$hits,b$hits)),gained=length(setdiff(b$hits,a$hits)),
    jaccard=if(length(u)) length(intersect(a$hits,b$hits))/length(u) else NA_real_)
}
for (k in unique(qc$study)) {
  message(k)
  a = readRDS(file.path("curated",paste0(k,".rds")))
  d = a$samples
  y = prepare_expression(a$expression,k,a$scale)$values
  s = qc[qc$study==k,]
  stopifnot(identical(s$id,colnames(y)),identical(d$id,s$id))
  flagged = s$id[nzchar(s$review)]
  if(k=="cell_cycle") {
    stopifnot(identical(d$position,1:14))
    for (id in c("YPR119W","YIL100W")) {
      for (drop in c("",flagged)) {
        keep = d$id!=drop
        v = y[id,keep]
        diagnostics[[length(diagnostics)+1]] = data.frame(study=k,check=id,omit=drop,
          metric="peak_hour",value=d$hours[keep][which.max(v)],secondary="span",value2=diff(range(v)))
      }
    }
    next
  }
  if(k=="covid19") {
    keep = complete.cases(d[,c("age","sex","severity")]) & d$sex %in% c("female","male")
    d = d[keep,]
    y = y[,keep]
  }
  stopifnot(all(flagged %in% d$id))
  baseline = fit(y,d,k)
  results[[k]] = data.frame(study=k,n=nrow(d),groups=length(unique(d$group)),tested=length(baseline$q),
                           bh_hits=length(baseline$hits),flags=length(flagged))
  for(drop in c("",flagged,if(length(flagged)>1)"ALL_FLAGS")) {
    keep = if(drop=="ALL_FLAGS") !d$id %in% flagged else d$id!=drop
    b = d[keep,,drop=FALSE]
    z = y[,keep,drop=FALSE]
    fit1 = if(drop=="") baseline else fit(z,b,k)
    if(nzchar(drop)) {
      delta = compare(baseline,fit1)
      omissions[[length(omissions)+1]] = data.frame(study=k,omit=drop,remaining=nrow(b),
        tested=length(fit1$q),hits=length(fit1$hits),lost=delta[1],gained=delta[2],jaccard=delta[3])
    }
    if(k=="primates_diet") {
      human = b$group %in% c("FastFoodDiet","HumanCafeDiet")
      idx = human | b$group=="ChimpanzeeDiet"
      e = b[idx,]
      e$group = ifelse(human[idx],"human","chimp")
      f = fit(z[,idx],e,k)
      direction = sapply(unique(e$batch),function(batch) rowMeans(z[,b$batch==batch & human,drop=FALSE])-rowMeans(z[,b$batch==batch & b$group=="ChimpanzeeDiet",drop=FALSE]))
      diagnostics[[length(diagnostics)+1]] = data.frame(study=k,check="human_chimp",omit=drop,
        metric="pooled_hits",value=length(f$hits),secondary="same_sign_in_batches",value2=sum(apply(direction[f$hits,,drop=FALSE],1,prod)>0))
    }
    if(k %in% names(targets)) {
      target = targets[[k]]
      ix = b$group %in% target[1:2]
      g = b[ix,,drop=FALSE]
      g$target_indicator = as.numeric(g$group==target[1])
      design = if(k=="covid19")model.matrix(~target_indicator+age+sex+severity,g) else model.matrix(~target_indicator,g)
      stopifnot(qr(design)$rank==ncol(design))
      j = which(a$features$symbol %in% target[-(1:2)])
      stopifnot(length(j)>0)
      beta = lm.fit(design,t(z[j,ix,drop=FALSE]))$coefficients
      effect = if(is.matrix(beta))beta[2,] else beta[2]
      # Verify signed effects independently by removing nuisance projections.
      stopifnot(colnames(design)[2]=="target_indicator")
      residual = qr.resid(qr(design[,-2,drop=FALSE]),as.numeric(g$group==target[1]))
      ref = z[j,ix,drop=FALSE] %*% residual/sum(residual^2)
      stopifnot(max(abs(ref-effect))<1e-10)
      # Test the stated two-group contrast itself for every feature, then adjust
      # within that contrast. The omnibus q value answers a different question
      # whenever a study has more than two groups.
      all_fit = lm.fit(design,t(z[,ix,drop=FALSE]))
      df_contrast = nrow(design)-ncol(design)
      sigma2 = colSums(all_fit$residuals^2)/df_contrast
      se = sqrt(sigma2*solve(crossprod(design))[2,2])
      usable = sigma2>1e-18/df_contrast & is.finite(se)
      p_contrast = rep(NA_real_,nrow(z))
      p_contrast[usable] = 2*pt(-abs(all_fit$coefficients[2,usable]/se[usable]),df_contrast)
      contrast_q = p.adjust(p_contrast,"BH")
      stopifnot(max(abs(all_fit$coefficients[2,j]-effect))<1e-10)
      markers[[length(markers)+1]] = data.frame(study=k,omit=drop,contrast=paste(target[1:2],collapse="-"),
        n=sum(ix),symbol=a$features$symbol[j],id=rownames(y)[j],effect=as.numeric(effect),
        contrast_q=contrast_q[j],
        overall_q=unname(fit1$q[rownames(y)[j]]))
    }
  }
  if(k %in% c("primates_diet","covid19")) {
    raw = fit(y,d,k,FALSE)
    for(j in 1:2) {
      key = paste0("pc",j)
      pc = as.numeric(s[[key]][match(d$id,s$id)])
      m = if(k=="primates_diet")model.matrix(~group+batch,d) else model.matrix(~group+age+sex+severity,d)
      r = function(x) sum(lm.fit(x,pc)$residuals^2)
      partial = 1-r(m)/r(m[,1:2,drop=FALSE])
      if(k=="primates_diet") partial = 1-r(m)/r(model.matrix(~group,d))
      diagnostics[[length(diagnostics)+1]] = data.frame(study=k,check=key,omit="",
        metric="partial_R2_nuisance_given_group",value=partial,secondary="unadjusted_hits",value2=length(raw$hits))
    }

  }
}
save_table = function(x,name) write.table(do.call(rbind,x),file.path(dest,paste0("validation_",name,".tsv")),sep="\t",quote=FALSE,row.names=FALSE,na="NA")
stopifnot(length(results)==11,sum(nzchar(qc$review))==22)
save_table(results,"groups")
save_table(markers,"markers")
save_table(omissions,"influence")
save_table(diagnostics,"design")
