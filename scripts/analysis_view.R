# Prepare a copy for analysis. Keep the original matrix for quality checks.
analysis_view = function(x) {
  stopifnot(is.matrix(x), is.numeric(x), nrow(x)>0, ncol(x)>0,
            all(is.finite(x)), !is.null(rownames(x)), !is.null(colnames(x)),
            !anyNA(rownames(x)), !anyNA(colnames(x)),
            all(nzchar(trimws(rownames(x)))), all(nzchar(trimws(colnames(x)))),
            !anyDuplicated(rownames(x)), !anyDuplicated(colnames(x)))
  control = grepl("^AFFX", rownames(x), ignore.case=TRUE)
  if (all(control)) stop("The input contains only control probes.")
  # Compare full profiles before filtering. A tie alone cannot identify its cause.
  repeat_profile = duplicated(as.data.frame(t(x)))
  keep = !repeat_profile
  list(expression=x[!control,keep,drop=FALSE],
       controls=rownames(x)[control],
       repeated=colnames(x)[repeat_profile],
       retained=colnames(x)[keep])
}
