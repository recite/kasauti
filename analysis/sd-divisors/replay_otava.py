"""Run on the released wheel and the fixed source tree in separate processes."""

import hashlib
import inspect
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from otava import analysis
from otava.change_point_divisive import base
from scipy.stats import ttest_ind


def digest(module):
    """Identify the upstream source actually imported for each run."""
    return hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()


def main():
    """Compare fixed-candidate tests and the complete default detector."""
    left = [0, 1, 2, 3]
    right = [2, 3, 4, 5]
    threshold = 0.05
    test = analysis.TTestSignificanceTester(max_pvalue=threshold)
    result = test.compare(left, right)
    candidate = base.CandidateChangePoint(index=len(left), qhat=1.0)
    point = test.change_point(candidate, np.array(left + right), [slice(None)])
    reference = ttest_ind(left, right, equal_var=True, alternative="two-sided")
    if not np.isclose(result.pvalue, point.stats.pvalue, rtol=0, atol=1e-14):
        raise ValueError("candidate and pair comparison disagree")
    if not np.isclose(reference.pvalue, 23 / 324, rtol=0, atol=1e-14):
        raise ValueError("raw-data p-value disagrees with the exact reference")
    # The five-unit shift puts the two p-values on either side of Otava's
    # default cutoff. This constructed fixture measures a possible consequence.
    series = [0, 1, 2, 3, 5, 6, 7, 8]
    retained, _ = analysis.compute_change_points(series)
    default = (
        inspect.signature(analysis.compute_change_points)
        .parameters["max_pvalue"]
        .default
    )
    at_four = test.compare(series[:4], series[4:])
    raw_at_four = ttest_ind(series[:4], series[4:], equal_var=True)
    payload = {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "otava_analysis_sha256": digest(analysis),
        "otava_base_sha256": digest(base),
        "left": left,
        "right": right,
        "threshold": threshold,
        "candidate_index": candidate.index,
        "otava_group_sds": [float(result.std_1), float(result.std_2)],
        "otava_compare_p": float(result.pvalue),
        "otava_candidate_p": float(point.stats.pvalue),
        "otava_candidate_is_significant": bool(test.is_significant(point)),
        "raw_ttest_df": float(reference.df),
        "raw_ttest_statistic": float(reference.statistic),
        "raw_ttest_p": float(reference.pvalue),
        "raw_ttest_reject": bool(reference.pvalue <= threshold),
        "automatic_detector": {
            "series": series,
            "default_threshold": default,
            "retained_indexes": [int(point.index) for point in retained],
            "candidate_four_p": float(at_four.pvalue),
            "raw_candidate_four_p": float(raw_at_four.pvalue),
        },
    }
    print(json.dumps(payload, indent=2))  # noqa: T201


if __name__ == "__main__":
    main()
