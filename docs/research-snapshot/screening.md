# Screening changelog claims

14 claim(s) declared across 6 package fixture(s); **13** screened.

A screen runs one fixture against the release that carried a fix and the release immediately before it, and asks whether any number moved. It is the cheap half of a bug record: no prose, no per-quantity expectations, no exposure probe. Only a screen that moved something is promoted.

## Verdicts

| verdict | n | meaning |
|---|---|---|
| `MOVED` | 5 | a quantity differs between the two releases |
| `NOT_TRIGGERED` | 4 | they agree; the fixture did not reach the defect |
| `UNEVALUABLE` | 4 | a version would not build, or the call errored |

**`NOT_TRIGGERED` is not a refutation.** It says a particular fixture, written from a particular reading of the entry, did not move a number -- which is a falsifiable statement about the fixture, not a verdict on the maintainer. Every fixture states a positive control, so a run that never reached the code is reported as `UNEVALUABLE` instead.

## What was screened

| entry | versions | verdict | moved | largest | control |
|---|---|---|---|---|---|
| `estimatr@0.6.0#11` | 0.4.0 → 0.6.0 | `MOVED` | 3/5 | 1.24e-05 | difference_in_means() had 4 blocks and unequal weights at once |
| `lmtest@0.9-35#2` | 0.9-34 → 0.9-35 | `MOVED` | 2/6 | 3.33e-01 | lm() aliased 1 coefficient(s), so bptest() saw a rank-deficient fit |
| `plm@1.5-9#3` | 1.4-0 → 1.5-12 ~ | `MOVED` | 2/6 | 4.65e-02 | phtest() ran against a between fit and via method = 'aux', both reporting degrees of freedom |
| `psych@1.9.12#26` | 1.8.12 → 1.9.12 | `MOVED` | 12/42 | 3.35e-02 | ICC() returned confidence limits alongside its estimates |
| `sandwich@2.5-0#7` | 2.4-0 → 2.5-0 | `MOVED` | 18/36 | 1.75e+00 | lm(cbind(y, y2) ~ .) is a multivariate lm, so vcovHC dispatches to vcovHC.mlm |
| `estimatr@0.12.0#7` | 0.12 → 0.14 ~ | `NOT_TRIGGERED` | 0/7 | -- | the treatment has 3 conditions, so condition1/condition2 genuinely subset it |
| `plm@1.2-8#2` | 1.2-7 → 1.2-8 | `NOT_TRIGGERED` | 0/13 | -- | vcovBK() on a one-regressor fit, where R drops the dimension, beside a two-regressor fit |
| `psych@2.4.4#3` | 2.4.3 → 2.4.6.26 ~ | `NOT_TRIGGERED` | 0/9 | -- | alpha() ran on data with 21 missing cell(s) |
| `psych@2.4.4#42` | 2.4.3 → 2.4.6.26 ~ | `NOT_TRIGGERED` | 0/6 | -- | alpha() was given a covariance matrix, not a correlation matrix |
| `plm@1.2-6#0` | 1.2-5 → 1.2-6 | `UNEVALUABLE` | -- | -- | -- |
| `plm@1.2-6#1` | 1.2-5 → 1.2-6 | `UNEVALUABLE` | -- | -- | -- |
| `plm@1.2-6#4` | 1.2-5 → 1.2-6 | `UNEVALUABLE` | -- | -- | -- |
| `psych@1.6.4#22` | 1.5.8 → 1.6.4 | `UNEVALUABLE` | -- | -- | -- |

`~` marks the 4 claim(s) whose stated fix version CRAN never shipped, so the pair straddles it rather than pinning it. `survival`'s NEWS is organised under headings like `2.35` that are not releases, and several versions it names went out through the author's own channel. A movement there is attributable to the span, not to one release, and the bisect is what narrows it.

## Fixtures

One fixture per package, not per bug. The shortlist concentrates -- `survival` alone is twelve claims -- so a dataset written once serves many entries, and what varies per claim is the call and its control.

* `fixtures/estimatr/`
* `fixtures/lmtest/`
* `fixtures/plm/`
* `fixtures/psych/`
* `fixtures/sandwich/`
* `fixtures/survival/`

# Screening the user's own fixes

**20** own-PR bug(s) screened: 18 `MOVED`, 0 `NOT_TRIGGERED`, 2 `UNEVALUABLE`.

Each fixture is the PR's own regression test, adapted to report numbers and a positive control. It runs on the commit the fix was written against (the merge base of the PR's head and its base branch) and on the PR's head, both built from source with `R CMD INSTALL` and keyed by sha. The verdicts mean what they mean above.

**At tip** and **in CRAN** compare the functions the fix changed, as text, at the base branch's current tip and in the current CRAN release against both sides of the screen. `buggy` means they read as at the merge base, so the screened behaviour is what a user gets there; `fixed` means they read as at the fix; `other` means neither, so the screen speaks only for the merge base.

| bug | PR | before → after | verdict | moved | largest | at tip | CRAN | in CRAN | control |
|---|---|---|---|---|---|---|---|---|---|
| `CBPS-32-single-covariate-names` | [#32](https://github.com/kosukeimai/CBPS/pull/32) open | `c0e60bb` → `6f81b70` | `MOVED` | 3/4 | -- | buggy | 0.24 | buggy | CBPS(treat ~ age) fitted an intercept and one non-constant covariate |
| `arm-29-bayespolr-scaled` | [#29](https://github.com/suyusung/arm/pull/29) merged | `315d412` → `241af01` | `MOVED` | 7/7 | 1.63e-02 | other | 1.15-3 | buggy | default scaled = TRUE with a 0/10 predictor and one of sd 0.25 |
| `arm-39-standardize-environment` | [#39](https://github.com/suyusung/arm/pull/39) merged | `315d412` → `5770986` | `MOVED` | 2/4 | 1.02e+00 | other | 1.15-3 | buggy | a global data frame named d exists beside the model's local d |
| `arm-40-bayesglm-aic-trials` | [#40](https://github.com/suyusung/arm/pull/40) merged | `315d412` → `23ef4f5` | `MOVED` | 2/5 | 4.30e-01 | other | 1.15-3 | buggy | binomial response with up to 12 trials; flat-prior coefficients equal glm's |
| `arm-41-bayesglm-na-action` | [#41](https://github.com/suyusung/arm/pull/41) merged | `315d412` → `329f88f` | `MOVED` | 4/6 | 1.00e+00 | other | 1.15-3 | buggy | two of 40 rows have a missing predictor and na.action = na.exclude was passed |
| `arm-41-bayesglm-unused-levels` | [#41](https://github.com/suyusung/arm/pull/41) merged | `315d412` → `329f88f` | `MOVED` | 8/12 | 3.32e-02 | other | 1.15-3 | buggy | the factor declares level 'a' and no row has it |
| `arm-42-bayesglm-zero-weights` | [#42](https://github.com/suyusung/arm/pull/42) merged | `315d412` → `37516fd` | `MOVED` | 3/6 | 3.03e-01 | other | 1.15-3 | buggy | gaussian bayesglm with one prior weight of 0 among 30 |
| `arm-45-bayesglm-control-maxit` | [#45](https://github.com/suyusung/arm/pull/45) merged | `315d412` → `44fb754` | `MOVED` | 4/5 | 9.90e-01 | other | 1.15-3 | buggy | bayesglm(maxit = 1) stopped after one iteration |
| `arm-46-bayesglm-gaussian-scaling` | [#46](https://github.com/suyusung/arm/pull/46) merged | `315d412` → `344c63f` | `MOVED` | 6/6 | 1.00e+00 | other | 1.15-3 | buggy | gaussian bayesglm with scaled = TRUE on a predictor of sd ~ 0.001 |
| `arm-48-sim-glm-nsims-1` | [#48](https://github.com/suyusung/arm/pull/48) merged | `315d412` → `4339fd3` | `MOVED` | 2/14 | 1.00e+00 | other | 1.15-3 | buggy | sim(glm, 5) equals mvrnorm(5) under the same seed |
| `arm-51-display-glmer-residual` | [#51](https://github.com/suyusung/arm/pull/51) merged | `315d412` → `090a35c` | `MOVED` | 4/6 | 1.00e+00 | fixed | 1.15-3 | buggy | display() printed error terms for a binomial glmer, a poisson glmer and an lmer |
| `arm-52-mermod-dic` | [#52](https://github.com/suyusung/arm/pull/52) merged | `315d412` → `05b1a09` | `MOVED` | 6/9 | 1.20e+00 | fixed | 1.15-3 | buggy | a REML lmer, an ML lmer and a binomial glmer were fitted |
| `fastLink-88-getMatches-single-col` | [#88](https://github.com/kosukeimai/fastLink/pull/88) open | `da2e889` → `73370d9` | `MOVED` | 4/6 | -- | buggy | 0.6.1 | buggy | dfB has exactly one column not in dfA, and both matches were returned |
| `fixest-703-r2-iv-weights` | [#703](https://github.com/lrberge/fixest/pull/703) open | `cf94613` → `896d90d` | `MOVED` | 2/4 | 6.56e-01 | buggy | 0.14.2 | buggy | a weighted IV fit with non-constant weights |
| `fixest-705-fixef-digit-labels` | [#705](https://github.com/lrberge/fixest/pull/705) open | `cf94613` → `5a12288` | `MOVED` | 3/4 | 1.00e+00 | buggy | 0.14.2 | buggy | unit labels are zero-padded digit strings and fixef() returned 10 unit effects |
| `lme4-1024-zero-weights` | [#1024](https://github.com/lme4/lme4/pull/1024) open | `8928890` → `71c50ae` | `MOVED` | 20/40 | 1.00e+00 | buggy | 2.1-0 | buggy | three rows of sleepstudy carry prior weight 0; the reference fit drops exactly those rows |
| `plm-78-within-weights-coef` | [#78](https://github.com/ycroissant/plm/pull/78) open | `c4ec485` → `92c15d5` | `MOVED` | 6/8 | 4.89e-03 | buggy | 2.6-7 | buggy | weights vary within every firm of Grunfeld |
| `wru-183-impute-loop` | [#183](https://github.com/kosukeimai/wru/pull/183) merged | `6fd31fa` → `e4722af` | `MOVED` | 7/7 | 1.00e+00 | fixed | 3.1.0 | other | predict_race() returned the one voter, whose surname is not in the dictionary |
| `lfe-4-fepois-pvalue` | [#4](https://github.com/r-econometrics/lfe/pull/4) open | `6b2fc53` → `228f638` | `UNEVALUABLE` | -- | -- | buggy | 3.1.1 | -- | before: 6b2fc531b4 would not build -- factor.c:23:12: error: call to undeclared function 'Calloc'; ISO C99 and later do not support implicit function declarations [-Wimplicit-function-declaration]; patched (r-alloc) still fails -- utils.c:168:61: error: call to undeclared function 'NAMED'; ISO C99 and later do not support implicit function declarations [-Wimplicit-function-declaration] -- NAMED/SET_NAMED are hidden in R 4.6 (R 4.6.0 NEWS) and reference counting has no equivalent count; MAYBE_SHARED and MAYBE_REFERENCED answer a different question |
| `lfe-7-condfstat-df1` | [#7](https://github.com/r-econometrics/lfe/pull/7) open | `6b2fc53` → `2b0cfc6` | `UNEVALUABLE` | -- | -- | buggy | 3.1.1 | buggy | before: 6b2fc531b4 would not build -- factor.c:23:12: error: call to undeclared function 'Calloc'; ISO C99 and later do not support implicit function declarations [-Wimplicit-function-declaration]; patched (r-alloc) still fails -- utils.c:168:61: error: call to undeclared function 'NAMED'; ISO C99 and later do not support implicit function declarations [-Wimplicit-function-declaration] -- NAMED/SET_NAMED are hidden in R 4.6 (R 4.6.0 NEWS) and reference counting has no equivalent count; MAYBE_SHARED and MAYBE_REFERENCED answer a different question |

# Screening bugs from issue trackers

**12** tracker candidate(s) screened: 5 `MOVED`, 1 `NOT_TRIGGERED`, 6 `UNEVALUABLE`.

Each candidate is a silent, result-changing defect that a maintainer confirmed or fixed, whose fix the linking stage located in a CRAN release. Each fixture is the reporter's reproducer or the fix commit's regression test, adapted to report numbers and a positive control; `docs/fixture-review.md` quotes the original beside each adaptation. None is promoted to a record until a person has approved its fixture.

| candidate | confirmed | fixture from | versions | verdict | moved | largest | control |
|---|---|---|---|---|---|---|---|
| [`kosukeimai/MatchIt#119`](https://github.com/kosukeimai/MatchIt/issues/119) | fix-merged | reproducer | 4.4.0 → 4.5.0 | `MOVED` | 5/5 | 1.00e+00 | in each ct stratum the controls include both values of pt, so every pair can differ on pt |
| [`r-spatial/spdep#74`](https://github.com/r-spatial/spdep/issues/74) | maintainer | reproducer | 1.2-1 → 1.2-2 ‡ | `MOVED` | 8/10 | 9.33e-01 | x is a list of two variables over all 49 Columbus tracts, and localC_perm's statistic equals localC's |
| [`vincentarelbundock/marginaleffects#1313`](https://github.com/vincentarelbundock/marginaleffects/issues/1313) | fix-merged | test inst/tinytest/test-pkg-brms.R | 0.24.0 → 0.25.0 † | `MOVED` | 3/6 | 1.99e+00 | a brms fit, so avg_comparisons() averaged posterior draws, over 8 Cndtn x TstTm cells |
| [`vincentarelbundock/marginaleffects#729`](https://github.com/vincentarelbundock/marginaleffects/issues/729) | fix-merged | test inst/tinytest/test-pkg-ordinal.R | 0.11.0 → 0.11.1 † | `MOVED` | 24/26 | -- | clm() on 3 ordered levels; predictions on a datagrid returned one row for each |
| [`ycroissant/plm#24`](https://github.com/ycroissant/plm/issues/24) | fix-merged | reproducer | 2.6-1 → 2.6-2 | `MOVED` | 3/9 | 4.86e-01 | AER::ivreg gives different estimates with and without the instrument intercept |
| [`stan-dev/bayesplot#138`](https://github.com/stan-dev/bayesplot/issues/138) | fix-merged | reproducer | 1.6.0 → 1.7.0 | `NOT_TRIGGERED` | 0/24 | -- | mcmc_areas_ridges_data(prob_outer = .30) returned an outer interval to compare |
| [`chjackson/msm#91`](https://github.com/chjackson/msm/issues/91) | fix-merged | test tests/testthat/test_simul.R | 1.7.1 → 1.8 ‡ | `UNEVALUABLE` | -- | -- | before: produced no result |
| [`joshuaulrich/xts#359`](https://github.com/joshuaulrich/xts/issues/359) | maintainer | reproducer | -- | `UNEVALUABLE` | -- | -- | before: no release within 3 of 0.12.2 builds (0.12.1, 0.12-0, 0.11-2): call to undeclared function 'ATTRIB' |
| [`joshuaulrich/xts#392`](https://github.com/joshuaulrich/xts/issues/392) | fix-merged | test inst/tinytest/test-split.R | -- | `UNEVALUABLE` | -- | -- | before: no release within 3 of 0.13.1 builds (0.13.0, 0.12.2, 0.12.1): call to undeclared function 'ATTRIB' |
| [`markvanderloo/stringdist#47`](https://github.com/markvanderloo/stringdist/issues/47) | fix-merged | reproducer | 0.9.4.1 → 0.9.4.2 | `UNEVALUABLE` | -- | -- | before: errored -- VECTOR_ELT() can only be applied to a 'list', not a 'character' |
| [`paul-buerkner/brms#452`](https://github.com/paul-buerkner/brms/issues/452) | fix-merged | test tests/testthat/tests.make_standata.R | 2.3.1 → 2.4.0 | `UNEVALUABLE` | -- | -- | before: errored -- is.atomic(cols2remove) is not TRUE |
| [`statnet/ergm#347`](https://github.com/statnet/ergm/issues/347) | fix-merged | reproducer | -- | `UNEVALUABLE` | -- | -- | after: no release within 3 of 4.1.2 builds (4.0.1, 4.0.0, 4.1.2, 4.2.1, 4.2.2): patched (r-alloc) still fails: call to undeclared function 'SET_TYPEOF' |

† The fix release differs from the one `candidates.csv` gives:
* `vincentarelbundock/marginaleffects#1313`: 0.5.0 in candidates.csv. candidates.csv gives 0.5.0 (tag), released 2022-05-17, two and a half years before the fix commit (2024-12-30). GitHub's compare of the commit against the tag 0.5.0 says "diverged", so that tag does not contain it. The repository has no 0.25.0 tag; 0.25.0 is the first CRAN release after the merge (2025-02-01), and the changelog entry linked to this candidate is marginaleffects@0.25.0#28.
* `vincentarelbundock/marginaleffects#729`: 0.5.0 in candidates.csv. candidates.csv gives 0.5.0 (tag), released 2022-05-17, ten months before the fix commit (2023-03-19). GitHub's compare of the commit against the tag 0.5.0 says "diverged", so that tag does not contain it; against the tag 0.11.1 it says "ahead", and the changelog entry linked to this candidate is marginaleffects@0.11.1#13.

‡ 2 screen(s) built at least one side from source rewritten by `kasauti.archaeology.compat`, because the release as shipped no longer compiles against this R. The rewrites are renames R's NEWS states one-to-one, and change no computation, but the verdict is about the patched source:
* `chjackson/msm#91`: before `r-alloc`
* `r-spatial/spdep#74`: after `dbl-constants`; before `dbl-constants`

The patches, and the NEWS item each rests on:

* `dbl-constants`: R 4.3.0 NEWS, C-Level Facilities: 'The deprecated S-compatibility macros DOUBLE_* in R_ext/Constants.h (included by R.h) have been removed.' Their definitions, kept commented out in R 4.6's Constants.h: DOUBLE_DIGITS DBL_MANT_DIG, DOUBLE_EPS DBL_EPSILON, DOUBLE_XMAX DBL_MAX, DOUBLE_XMIN DBL_MIN.
* `r-alloc`: R 4.5.0 NEWS, C-Level Facilities: 'Strict R headers are now the default. This removes the legacy definitions of PI, Calloc, Realloc and Free: use M_PI, R_Calloc, R_Realloc or R_Free instead.'
