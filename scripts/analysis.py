"""Prepare one supplied feature-by-sample matrix for within-study exploration."""
from typing import NamedTuple

import numpy as np
import pandas as pd


class Analysis(NamedTuple):
    values: pd.DataFrame
    scale: str
    rule: str


def prepare_expression(x: pd.DataFrame, study: str, scale: str) -> Analysis:
    """Apply once to supplied values. Preserve labels and the original matrix."""
    if not np.isfinite(x.to_numpy()).all():
        raise ValueError("Expected finite measurements")
    if study == "medulloblastoma":
        if scale != "natural log":
            raise ValueError("Replace obsolete medulloblastoma data with release 2026-12-18.3")
        return Analysis(x / np.log(2), "log2(signal + 20)", "x / ln(2)")
    if scale == "linear":
        if study == "cognitive_aging":
            if (x < 0).any().any():
                raise ValueError("Expected nonnegative intensities")
            return Analysis(np.log2(x + 1), "log2(intensity + 1)", "log2(x + 1)")
        if study not in {"african_apes", "hdac1", "irf6"} or (x <= 0).any().any():
            raise ValueError("Check study and positive intensity requirement")
        return Analysis(np.log2(x), "log2 intensity", "log2(x)")
    if scale not in {"log2", "log2 RMA", "log2(TPM + 1)",
                     "signed log ratio", "within-array z score"}:
        raise ValueError(f"Unknown scale {scale}")
    return Analysis(x.copy(), scale, "unchanged")
