# Kasauti · कसौटी · When does statistical software change the answer?

Kasauti asks when a statistical software update changes the answer you would report. On the same ten observations, scikit-learn 1.0.2 gave two clusterings a similarity score of **1.25 on a scale from 0 to 1**. Version 1.1.0 gave **0**. The defect appeared with two choices of normalization. A test using only the default would have missed it. [Inputs, settings and results](bugs/python/scikit-learn/1.1.0-nmi-unbounded/NOTES.md)

We run the same calculation on successive releases, check what the release notes say, and search published replication code for the conditions that trigger a verified defect. In our companion project, Milaan, we also run the same statistical task in R and Python and test which settings make the answers agree. Together they ask three questions. **Did the number move? Where did the calculations diverge? What consequence can we demonstrate?**

## What changed across releases?

The sampling frame covers **131 R packages** used in replication code. Kasauti ran 26 probes across the release histories of 12 R packages. A probe fixes the input and statistical call and records outputs such as the estimate, its standard error, and the number of observations used. Eight packages came from the sampling design. Four entered through earlier investigations. [Sampling design](docs/method.md) · [Release-by-release measurements](sweeps/)

| Finding | What the measurements support |
|---|---|
| **Release notes named 5 of 7 result-changing releases** in the eight designed-sample packages. | Six releases moved a numerical output by more than 1%. One made an output appear. Including the four additional packages, release notes named 14 of 21 changes. With seven changes in the designed sample, the estimated documented share is imprecise. [Analysis and uncertainty intervals](docs/research-snapshot/estimands.txt) |
| **A package can change the sample while returning the same coefficient.** | Given 260 rows, `fixest` 0.12.1 kept all 60 groups. Version 0.13.2 dropped 20 groups with one observation each. Both returned a slope of 1.601448. A comparison of coefficients alone would have missed the change in the reported sample size from 260 to 240. [Measurements](sweeps/fixest/singletons.json) |
| **A covariance correction made a standard error 5.78 times larger.** | In a regression with two clustering dimensions, the `lfe` correction moved the standard error from 0.01241 to 0.07177 and the t statistic from 83.03 to 14.36. We reproduced both behaviors by switching the documented correction off and on in one release. [Calculation and reproduction](bugs/r/lfe/2.5-multiway-cluster-psdef/NOTES.md) |

How far back we can test depends on what still runs. Using the current-R build environment, 97 of 97 attempted `psych` releases built, compared with 2 of 64 for `lfe`. Three additional `lfe` build attempts succeeded using an older R environment. The designed sample contains 25 stretches over which a result held. Too many were still open at the last observation to estimate a median duration. A separate set of 470 usable issue citations gives a median of 55 days from public report to release. Those citations measure the time after a report. Dating how long a defect went undiscovered requires evidence of when that same defect began. [Build attempts by environment](docs/research-snapshot/builds.csv) · [Duration and issue analysis](docs/research-snapshot/estimands.txt) · [Dating individual defects](docs/research-snapshot/dating.md)

## Do R and Python give the same answer?

In Milaan’s 500-case survey, **236 cases ran an R implementation and a Python implementation on the same inputs**. The answers agreed within the numerical tolerance in **200** and differed in **36**. One example is the median absolute deviation. Asked for the median distance from the sample median, Python’s SciPy returned **4.5**. R’s `stats::mad()` multiplied that distance by a factor used to estimate the standard deviation of normal data and returned **6.6717**. Setting `constant = 1` in R reproduced **4.5**. [Measured comparisons and settings](docs/milaan-comparisons.csv)

| Comparison in the survey | Pairs tested | Agreed within tolerance | Flagged |
|---|---:|---:|---:|
| R package and Python package | 236 | 200 | 36 |
| Two Python packages | 29 | 28 | 1 |
| Two releases of the same Python package | 500 | 498 | 2 |

An earlier comparison shows what this can cost in a regression table. On the same time series, R’s `sandwich::NeweyWest()` gave a slope standard error of **3.368**. Python’s statsmodels gave **0.478** with three lags. The R default applies a step called prewhitening to the regression’s score series and selects the lag length from the data. Turning off prewhitening and setting three lags in R reproduced **0.478**. The corresponding t statistics were about **0.6 and 4.3**. This case predates the survey. [Data and step-by-step comparison](https://github.com/recite/milaan/blob/main/cases/robust_se/hac_newey_west/NOTES.md)

## Where did the calculations diverge?

One surveyed case differed both across packages and across releases, giving **39 flagged pairs across 38 cases**. All **nine** cases with a diagnosed, material difference for the same intended quantity came from the R–Python comparisons. Three of the nine deliberately contrasted explicit policies. The procedures were chosen for breadth, so these counts describe the tested inputs. [Labeled findings](docs/milaan-comparisons.csv) · [Milaan project](https://github.com/recite/milaan)

| Where the difference first entered | Flagged pairs | Same intended quantity and material consequence |
|---|---:|---:|
| Effective data (rows, values, weights or time windows used) | 13 | 6 |
| Target quantity computed | 4 | 1 |
| Point-estimation rule | 13 | 1 |
| Uncertainty or decision rule | 5 | 0 |
| Computational execution | 3 | 1 |
| Output extraction or comparison | 0 | 0 |
| Cause unresolved | 1 | 0 |
| **Total** | **39** | **9** |

Read the first row as follows. In 13 comparisons, the calculations first parted ways in the data they actually used. In six, we could establish that the analyst wanted the same quantity and the difference mattered on the fixture. For example, both calls were asked for the return on the same portfolio. Python’s pandas matched weights to assets by name and gave **33.25%**. Base R multiplied the vectors by position, assigned the 50% equity weight to a different asset and gave **16.50%**. Of the other seven, four deliberately defined different populations or summaries and three left the intended definition unclear. [Individual judgments](docs/milaan-comparisons.csv)

The linked table preserves the 39 flagged primary pairs from Milaan’s findings ledger, with package versions, observed values and the reason for each judgment. The labels also record what an analyst could reasonably expect. A missing-value policy may be an explicit choice. A generic standard-deviation call can silently choose between divisors of *n* and *n* − 1 even when both analysts want population dispersion. Each comparison gets a separate judgment of whether the consequence is material, negligible or unclear. For example, a prediction can move beyond the numerical tolerance while its practical importance remains unclear because the task specifies no decision or cost of error.

## Does a discrepancy reach the reported decision?

Apache Otava 0.8.0 handed a standard deviation computed with divisor *n* to a SciPy test that requires divisor *n* − 1. On the constructed series `[0, 1, 2, 3, 5, 6, 7, 8]`, the default detector reported a change after the fourth observation (p = 0.000730). We replayed the upstream fix on the same data. It gave p = 0.001547, agreed with the raw-data test and cleared the alert at the default cutoff of 0.001. In a separate comparison, statsmodels gave the same pooled test result under either descriptive SD setting because it computed the variance it needed from sums of squares. [Inputs, code, results and archive follow-up](analysis/sd-divisors/README.md)

These cases motivate a second question beyond how often releases move a test result. Among published analyses that use a particular statistical procedure, what fraction would report a materially different result after repairing a verified software error, holding the data and intended analysis fixed? Answering this requires sampling analyses before learning which ones change and counting the ones that already compute the intended result.

## Which published analyses could have encountered a defect?

Kasauti's archive index identifies **152 replication archives** whose code matches a recorded trigger. **92** were published inside a matching defect's estimated time window. The index includes provisional records and defects with uncertain introduction dates. These are leads for replay. Establishing that a paper's result changed requires its runtime inputs, the package version it used and a comparison to the reported estimate. Publication dates approximate when the software was run. [Browse by archive](docs/research-snapshot/BY-PAPER.md) · [Release-based defect records](bugs/INDEX.md) · [How exposure is measured](docs/research-snapshot/exposure.md)

We read **207 of 369** exposed entries in package changelogs, starting with the functions used in the most replication scripts. Of **13 claims screened**: 5 moved a number, 4 did not, 4 could not be evaluated. [Changelog classification](docs/classification.md)

Of 20 proposed upstream fixes tested separately, 18 changed an output between the original and patched code and two could not be evaluated. Twelve additional issue-tracker candidates yielded five changes, one agreement and six unevaluable tests. [Screening results and controls](docs/research-snapshot/screening.md) · [Tracker fixture review](docs/research-snapshot/fixture-review.md)

## Reproduce the results

With R and the `survival` package installed, reproduce the release-history estimates from the saved tables at the repository root.

```sh
Rscript --vanilla analysis/estimands.R
```

For the Python tools, clone [Milaan](https://github.com/recite/milaan) alongside Kasauti so `../milaan` resolves, then run these commands.

```sh
make install
make check
```

The [data dictionary](data/dictionary.md) describes the released tables. The [sampling frame](docs/sampling-frame.md) explains how replication code informed the choice of packages and functions. The [research snapshot](docs/research-snapshot/README.md) preserves the extended screening and exposure results quoted above. Individual [bug records](bugs/INDEX.md) give the inputs, affected versions, and evidence needed to reproduce each finding.
