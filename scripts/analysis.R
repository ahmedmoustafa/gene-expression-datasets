# Apply once to the supplied expression matrix, never to a previous result.
prepare_expression = function(x, study, scale) {
  stopifnot(is.matrix(x), is.numeric(x), all(is.finite(x)), length(scale)==1L)
  if (scale == "linear") {
    if (study == "cognitive_aging") {
      stopifnot(all(x >= 0))
      return(list(values=log2(x + 1), scale="log2(intensity + 1)", rule="log2(x + 1)"))
    }
    stopifnot(study %in% c("african_apes", "hdac1", "irf6"), all(x > 0))
    return(list(values=log2(x), scale="log2 intensity", rule="log2(x)"))
  }
  stopifnot(scale %in% c("log2", "log2 RMA", "log2(TPM + 1)",
                         "signed log ratio", "within-array z score"))
  list(values=x, scale=scale, rule="unchanged")
}
