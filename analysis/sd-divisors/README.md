# When a standard deviation changes a decision

Apache Otava monitors time series for changes. Its 0.8.0 release fed NumPy's default standard deviations into a SciPy function that requires sample standard deviations. On the eight values below, that choice determines whether Otava raises an alert. Otava's developers had already identified and fixed the defect. We replayed the published wheel, the commit immediately before the fix and the fixed commit with identical dependencies. [Release source](https://github.com/apache/otava/blob/1ceb1537a49d516cf6cef9a79bea6926002082f8/otava/analysis.py#L107-L145) · [Upstream fix](https://github.com/apache/otava/pull/194)

## From eight observations to an alert

Input to the default detector: `[0, 1, 2, 3, 5, 6, 7, 8]`. Index 4 is the split between 3 and 5. We chose the five-unit shift to put the candidate near Otava's default cutoff of 0.001.

| Otava code | p-value at the split | Final alert |
|---|---:|---|
| 0.8.0 release | 0.00073032 | Index 4 |
| Immediate parent of the fix | 0.00073032 | Index 4 |
| Upstream fix | 0.00154742 | None |

Each group has four observations with squared deviations summing to 5. NumPy's default divides by 4, giving an SD of 1.1180. SciPy's summary-data test expects division by 3, giving 1.2910. Feeding it the smaller value exaggerates the evidence for a change. Running the same pooled Student test on the raw observations gives 0.00154742. A regression test comparing the raw and summarized paths would catch this defect. [NumPy convention](https://numpy.org/doc/stable/reference/generated/numpy.std.html) · [SciPy input contract](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind_from_stats.html) · [Release output](otava-0.8.0.json) · [Parent](otava-fix-parent.json) · [Fix](otava-fixed.json)

**A package can absorb the difference.** For groups `[0,1,2,3]` and `[2,3,4,5]`, statsmodels' pooled test gives p = 0.07098765 under either descriptive SD setting. It computes the pooled variance from sums of squares and the residual degrees of freedom. R's pooled raw-data test agrees. SciPy's summary-data test gives 0.07098765 with the required SD and 0.04469043 with the smaller SD. SciPy's own standard-error function also uses the sample divisor by default. The relevant unit is a particular sequence of calls. [Results](results.csv) · [statsmodels implementation](https://github.com/statsmodels/statsmodels/blob/v0.14.6/statsmodels/stats/weightstats.py) · [SciPy standard error](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.sem.html)

**How often would this error matter in a specified setting?** Consider a single prespecified two-sided pooled test at 5%, with two independent normal groups of equal size and identical means and variances. The wrong SD inflates the test statistic by √(n/(n−1)). At four observations per group the probability of rejecting a true null rises from 5% to **7.84%**. At 100 per group it is **5.11%**. Otava searches over possible splits, so estimating its overall false-alert rate would require specifying a time-series process and running the entire detector. [Calculation](replay.py) · [Results by group size](results.csv)

## What reaches research code?

In the RELATIO replication archive, two scripts print mean prediction accuracy plus or minus 1.96 times the default NumPy SD of five fold accuracies divided by √5. For any five nonconstant scores, this produces a margin 10.56% narrower than changing only the divisor to 4. Both use overlapping training sets, so the coverage of either interval remains an open question. We verified the archived source and the width ratio. Whether a published conclusion changes requires replaying the reported analysis. [Entities script](https://dataverse.harvard.edu/file.xhtml?fileId=6787746) · [Narratives script](https://dataverse.harvard.edu/file.xhtml?fileId=6787736)

The Softverse screen was opportunistic. All 15 indexed mentions of SciPy's summary-data t-test came from bundled SciPy test code in a single deposit. In another archive, similar-looking `.std()` calls operated on pandas data frames, which already use the sample divisor. Count a use only after checking the object, the consumer and the reported output. [Search coverage, public file IDs and adjudications](corpus.json)

## What to estimate next

Keep a tally of distinct verified mechanisms for discovery. For a rate, freeze a dated frame of replication deposits, sample deposits with known probabilities, and select one headline result per deposit by a rule written before replay. For the SD study, define eligibility as a result whose computation uses an SD in the statistical procedure under review. Include correct calls and differences that cancel. For each eligible result, hold the data, intended quantity and model fixed and compare the original output with the smallest verified repair. Record the signed difference in the units the paper reports. Also record whether the repair changes a prespecified decision or exceeds a materially important difference defined for that outcome.

The target is the fraction of eligible selected results that change materially. Weight back to the frame if selection probabilities differ. Keep unresolved replays in the denominator and show the range obtained by counting them all as unchanged or all as changed. Report uncertain eligibility separately. The constructed fixtures and archive leads above supply mechanisms and test cases. They do not supply this rate.

## Replay

From the repository root, use a scratch directory and separate environments for the package panel and historical Otava stack.

```sh
work=$(mktemp -d)
uv venv --python 3.13 "$work/panel"
uv pip install --python "$work/panel/bin/python" numpy==2.5.1 scipy==1.18.0 statsmodels==0.14.6
"$work/panel/bin/python" analysis/sd-divisors/replay.py
Rscript -e 'print(t.test(0:3, 2:5, var.equal=TRUE)$p.value, digits=15)'

uv venv --python 3.13 "$work/otava"
uv pip install --python "$work/otava/bin/python" apache-otava==0.8.0 numpy==2.2.0 scipy==1.16.3
"$work/otava/bin/python" analysis/sd-divisors/replay_otava.py
git clone https://github.com/apache/otava.git "$work/source"
git -C "$work/source" checkout --detach f6a341e1ac47468fb62460ff21ed058427e6012e
PYTHONPATH="$work/source" "$work/otava/bin/python" analysis/sd-divisors/replay_otava.py
git -C "$work/source" checkout --detach d0fdf972f9e59b3e96461fc4323b8d5ab79cf0cd
PYTHONPATH="$work/source" "$work/otava/bin/python" analysis/sd-divisors/replay_otava.py
```
