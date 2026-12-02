"""Trace dispersion conventions into a fixed two-sample decision and a null risk."""

import csv
import math
import statistics
import sys

import numpy as np
import scipy
import statsmodels
from scipy import stats
from statsmodels.stats.weightstats import CompareMeans, DescrStatsW


def main():
    """Print the observed outputs. Run from Kasauti's Python environment."""
    left = np.array([0.0, 1.0, 2.0, 3.0])
    right = left + 2
    alpha = 0.05
    n = len(left)
    sample_sd = statistics.stdev(left)
    diff = statistics.mean(left) - statistics.mean(right)
    hand_t = diff / (sample_sd * math.sqrt(2 / n))
    raw = stats.ttest_ind(left, right, equal_var=True)
    # At two groups of four and a two-unit shift the squared t statistic is 4.8.
    if not math.isclose(hand_t**2, 4.8) or not math.isclose(raw.statistic, hand_t):
        raise ValueError("raw-data test disagrees with the fixed-design calculation")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["path", "version", "quantity", "value"])
    writer.writerow(["NumPy array.std default", np.__version__, "group SD", left.std()])
    writer.writerow(
        ["SciPy sem default", scipy.__version__, "group mean SE", stats.sem(left)]
    )
    writer.writerow(["SciPy raw observations", scipy.__version__, "p", raw.pvalue])
    for ddof in (0, 1):
        summarized = stats.ttest_ind_from_stats(
            left.mean(), left.std(ddof=ddof), n, right.mean(), right.std(ddof=ddof), n
        )
        test = CompareMeans(DescrStatsW(left, ddof=ddof), DescrStatsW(right, ddof=ddof))
        _, pooled_p, _ = test.ttest_ind(usevar="pooled")
        writer.writerow(
            [
                f"SciPy supplied SD ddof={ddof}",
                scipy.__version__,
                "p",
                summarized.pvalue,
            ]
        )
        writer.writerow(
            [
                f"statsmodels descriptive ddof={ddof}",
                statsmodels.__version__,
                "p",
                pooled_p,
            ]
        )
        if not math.isclose(pooled_p, raw.pvalue):
            raise ValueError("descriptive divisor leaked into the pooled test")
        if (summarized.pvalue < alpha) != (ddof == 0):
            raise ValueError("the documented decision contrast did not reproduce")

    for n_per_group in (2, 4, 5, 10, 20, 100):
        df = 2 * n_per_group - 2
        critical = stats.t.isf(alpha / 2, df)
        # Under this null the correct statistic follows t(df). Using n rather
        # than n-1 in both variances inflates its magnitude by sqrt(n/(n-1)).
        critical_on_correct_scale = critical * math.sqrt(
            (n_per_group - 1) / n_per_group
        )
        risk = 2 * stats.t.sf(critical_on_correct_scale, df)
        writer.writerow(
            [
                f"fixed null comparison n={n_per_group}/group",
                scipy.__version__,
                "rejection probability with wrong SD",
                risk,
            ]
        )


if __name__ == "__main__":
    main()
