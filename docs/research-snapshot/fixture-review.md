# Fixture review: tracker-sourced screens

The PRD (section 3, S) requires a person to approve each fixture before its
screen can become a bug record. This page is for that review: nothing below has
been promoted to `bugs/`.

For each screened candidate: the issue, the code it started from (quoted as the
agent reading recorded it in `data/discovery/proposals.json`, or, where the
reading recorded none, as the fix commit's test has it), the fixture as written,
what was changed and why, the positive control, and the verdict. The verdicts and
numbers are in `screens/<pkg>/<slug>.json` and the third table of
`docs/screening.md`.

**What to check.** For each fixture: does the adapted code still reach the
mechanism the issue describes? Would its quantities move if the bug were present,
and stay put if it were not? Is the control a real test that the condition held,
or a formality? The changes most worth arguing with are flagged **Judgment call**.

Which candidates were screened: the 39 in-scope readings (RESULT_CHANGING, silent,
not NOT_A_BUG), narrowed to those that are (a) `fix-merged` or `maintainer`,
(b) have a fix located in a release, and (c) have a reproducer, or a regression
test in the fix commit. Twelve qualify. The skipped 27 are listed at the end.

---

## 1. `ycroissant/plm#24`: IV ignores a suppressed instrument intercept: **MOVED**

Issue: <https://github.com/ycroissant/plm/issues/24>. Exposure: 184 deposits at
tier 2, 0 at tier 3.

Reproducer (as quoted; printed output trimmed here):

```r
library("plm"); library("ivreg"); library("AER")
data("SeatBelt", package = "pder")
SeatBelt$occfat <- with(SeatBelt, log(farsocc / (vmtrural + vmturban)))
formiv1 <- occfat ~ log(usage) + log(percapin) | log(percapin) + ds + dp + dsp
formiv2 <- occfat ~ log(usage) + log(percapin) | log(percapin) + ds + dp + dsp + 0
plm(formiv1, SeatBelt, model = "pooling")   # 7.56412 0.17686 -1.17226
plm(formiv2, SeatBelt, model = "pooling")   # 7.56412 0.17686 -1.17226  (same)
AER::ivreg(formiv2, data = SeatBelt)        # 0.57379 -0.02646 -0.47789
```

Fixture: `fixtures/plm/issue24_iv_no_intercept.R`

```r
formiv1 <- log(sales) ~ log(price) + log(pop) | log(pop) + log(cpi) + log(ndi)
formiv2 <- log(sales) ~ log(price) + log(pop) | log(pop) + log(cpi) + log(ndi) + 0
plm1 <- plm(formiv1, Cigar, model = "pooling", index = index)
plm2 <- plm(formiv2, Cigar, model = "pooling", index = index)
aer2 <- AER::ivreg(formiv2, data = Cigar)
```

Changed: `pder::SeatBelt` is not installed, so the fixture uses plm's own `Cigar`
panel with an IV formula of the same shape. **Judgment call:** the data are not
the reporter's; the mechanism (the `+ 0` in the instrument part) is the same.

Control: `AER::ivreg` gives different estimates with and without the instrument
intercept, so the `+ 0` matters on these data.

Verdict: **MOVED**, 2.6-1 → 2.6-2. In 2.6-1, `plm(formiv2)` returns exactly
`plm(formiv1)`'s coefficients (5.2255, -0.0621, -0.0227). In 2.6-2 it returns
`AER::ivreg(formiv2)`'s (5.6019, -0.1121, -0.0442). The comparators
(`plm(formiv1)` and `ivreg(formiv2)`) do not move. Largest move: 0.49 relative.

## 2. `kosukeimai/MatchIt#119`: `antiexact` ignored next to `exact`: **MOVED**

Issue: <https://github.com/kosukeimai/MatchIt/issues/119>. Exposure: 134 deposits
at tier 2, 0 at tier 3.

Reproducer (as quoted):

```r
library(optmatch)
library(MatchIt)
data(nuclearplants)
set.seed(1)
match_antiexact <- matchit(pr~ct, data=nuclearplants, exact= ~ct, antiexact = ~pt, method = "nearest")
testdat <- match.data(match_antiexact, drop.unmatched=TRUE)
```

Fixture: `fixtures/MatchIt/issue119_antiexact.R`

```r
data("nuclear", package = "boot", envir = environment())
set.seed(1)
m <- matchit(pr ~ ct, data = nuclear, exact = ~ct, antiexact = ~pt, method = "nearest")
md <- match.data(m, drop.unmatched = TRUE)
same_pt <- tapply(md$pt, md$subclass, function(v) length(unique(v)) == 1)
```

Changed: optmatch is not installed, so the data come from `boot::nuclear`.
optmatch's `?nuclearplants` says the data are the same as boot's `nuclear`,
with only the row names changed. The reporter inspected `testdat` by eye; the
fixture counts what they were looking for, the matched pairs whose plants share
`pt`.

Control: in each `ct` stratum the controls include both values of `pt`, so every
pair could differ on `pt`.

Verdict: **MOVED**, 4.4.0 → 4.5.0. Pairs sharing `pt`: 2 of 4 → 0 of 6. The
number matched also changes (8 → 12 units), so 4.5.0 changed which units match,
not only whether antiexact holds.

## 3. `vincentarelbundock/marginaleffects#1313`: `by = data.frame` on a Bayesian fit: **MOVED**

Issue: <https://github.com/vincentarelbundock/marginaleffects/issues/1313>.
Exposure: 31 deposits at tier 3, the most of the 39, but see the caveat in the
summary: the reading's trigger is "`by` present", and most of those calls pass a
character vector, not a data frame.

The reading recorded no reproducer. The fix commit's test
(`inst/tinytest/test-pkg-brms.R @ d16c5a28`), quoted:

```r
set.seed(48103)
Cndtn <- factor(c("PC", "QR", "TK", "NG"))
...
mdl <- brm(Y ~ TstTm + (TstTm:Cndtn) * Age, data = data)
by <- data.frame(Cndtn = c("PC", "PC", "QR", "QR", "TK", "TK", "NG", "NG"),
                 TstTm = c("0", "1", "0", "1", "0", "1", "0", "1"),
                 by = c("PC0", "PC1", "QR0", "QR1", "LG0", "LG1", "LG0", "LG1"))
cmp1 <- avg_comparisons(mdl, datagrid(Cndtn = c("PC", "QR", "TK", "NG"),
                        grid_type = "counterfactual"), variables = "Age", by = by)
cmp2 <- avg_comparisons(mdl, datagrid(...), variables = "Age", by = c("Cndtn", "TstTm"))
expect_equivalent(subset(cmp1, by == "PC1")$estimate,
                  subset(cmp2, Cndtn == "PC" & TstTm == 1)$estimate)
```

Fixture: `fixtures/marginaleffects/issue1313_by_data_frame.R`. The data, formula
and both calls are verbatim; the only change is the `brm()` call:

```r
mdl <- brm(Y ~ TstTm + (TstTm:Cndtn) * Age, data = data,
           seed = 1313, chains = 2, iter = 1000, cores = 1, refresh = 0)
```

Changed: the test leaves `brm()`'s seed to chance. Unseeded, the two releases'
posteriors would differ for reasons unrelated to this defect. The defect is in
how draws are averaged afterwards, so fewer draws do not matter. Each
`expect_equivalent` becomes its two estimates. marginaleffects does not import
brms, so the catalogue declares `needs: [brms]`, and the screen installs current
brms into each version's library. **Judgment call:** that is new machinery
(`library.install_needs`).

Control: a brms fit, so `avg_comparisons()` averaged posterior draws over the 8
`Cndtn × TstTm` cells.

Verdict: **MOVED**, 0.24.0 → 0.25.0. The character-`by` comparator agrees to 15
digits across the two releases, so the posteriors are identical. The data-frame
`by` estimates move: PC1 -0.086 → 0.450, PC0 and LG0 -0.388 → 0.394. In 0.25.0
they equal the character-`by` cells, as the test expects. In 0.24.0 they do not.
Largest move: 1.99 relative (a sign flip).

## 4. `vincentarelbundock/marginaleffects#729`: `clm()` aggregation and elasticities: **MOVED**

Issue: <https://github.com/vincentarelbundock/marginaleffects/issues/729>.
Exposure: 1 deposit at tier 2.

The reading recorded no reproducer, but the issue has a long one (quoted in part):

```r
Model <- clm(cyl ~ hp + carb, scale = ~ vs, data = mtcars %>% mutate(cyl = factor(
    cyl, levels = c(4, 6, 8), labels = c("small", "medium", "large"))))
predictions(Model, newdata = datagrid(), hypothesis = "b1 = 0")   # b1 refers to small
predictions(Model, by = T, hypothesis = "b1 = 0")                 # b1 refers to large
predictions(Model, by = c("carb"))                                 # 0.333 everywhere, NA SEs
```

The fix commit's test (`inst/tinytest/test-pkg-ordinal.R @ 1e826723`):

```r
mod <- clm(cyl ~ hp + carb, scale = ~vs, data = dat)
mfx <- avg_slopes(mod, slope = "eyex"); expect_inherits(mfx, "slopes")
mfx <- avg_slopes(mod, slope = "dyex"); expect_inherits(mfx, "slopes")
```

Fixture: `fixtures/marginaleffects/issue729_clm_elasticity.R`

```r
b1_grid <- predictions(mod, newdata = datagrid(), hypothesis = "b1 = 0")$estimate
b1_by   <- predictions(mod, by = TRUE, hypothesis = "b1 = 0")$estimate
by_carb <- as.data.frame(predictions(mod, by = "carb"))
for (slope in c("eyex", "dyex")) tryCatch(avg_slopes(mod, slope = slope), error = ...)
```

Changed: the test only covers the loud part of the issue (`eyex`/`dyex` error), so
the first screen of the test alone came back UNEVALUABLE ("before: errored").
**Judgment call:** the fixture now uses the issue's own code for the silent parts,
as quantities. The test's calls stay in the fixture, but whether they error is a
diagnostic, so a loud failure going away cannot be read as a moved number.
`by_carb` estimates are keyed by outcome level, so reordered rows are not read
as changed values.

Control: `clm()` on 3 ordered levels; predictions on a datagrid returned one row
for each.

Verdict: **MOVED**, 0.11.0 → 0.11.1. In 0.11.0, `predictions(by = "carb")` returns
0.333 for every carb value, an average over the three outcome probabilities. In
0.11.1 it returns one estimate per level and carb. All 24 by-carb quantities
appear or vanish, so the judge counts them as moved. The reported `b1` defect
does not move: `by = TRUE` gives 0.4335 in both releases, the "large"
probability the reporter flagged, while the datagrid `b1` gives 0.0029
("small"). As far as this pair shows, that part was not changed by 0.11.1. In
0.11.0 the test's `eyex`/`dyex` calls error; in 0.11.1 they run.

Also note: `candidates.csv` links both marginaleffects candidates to 0.5.0, a tag
that GitHub's compare says does not contain either fix commit. Both catalogue
rows override it, giving the reason (`fixtures/marginaleffects/tracker.yaml`).
The linking stage's tag resolution should be checked; I did not fix it.

## 5. `stan-dev/bayesplot#138`: `prob_outer` ignored in `mcmc_areas_ridges()`: **NOT_TRIGGERED**

Issue: <https://github.com/stan-dev/bayesplot/issues/138>. Exposure: 0.

Reproducer (as quoted):

```r
library(bayesplot)
m <- shinystan::eight_schools@posterior_sample
mcmc_areas_ridges(m, pars = "mu", regex_pars = "theta", prob_outer = .30) +
  ggplot2::ggtitle("Treatment effect on eight schools (Rubin, 1981)")
```

Fixture: `fixtures/bayesplot/issue138_prob_outer.R`

```r
x <- example_mcmc_draws(params = 4)
run <- cc_capture(mcmc_areas_ridges_data(x, prob_outer = .30))
# per parameter x interval: interval_width, min(x), max(x)
```

Changed: shinystan is not installed, so the fixture uses bayesplot's own example
draws. A plot is not a number, so the fixture reads the plotted data from
`mcmc_areas_ridges_data()`, which `mcmc_areas_ridges()` calls with the same
arguments.

Control: the call returned an outer interval to compare.

Verdict: **NOT_TRIGGERED**, 1.6.0 → 1.7.0; all 24 quantities agree. This is
probably right, not a weak fixture. The fix (`89ce3477`) keeps the
`sort(c(prob, prob_outer))` that swaps the values, and adds a warning when
`prob_outer < prob`. With the default `prob = 1`, `prob_outer = .30` was always
the inner interval, and still is. The reading's RESULT_CHANGING/silent label
looks wrong: the fix made the swap loud, it did not change the result.

## 6. `paul-buerkner/brms#452`: `mi()` drops rows for dotted names: **UNEVALUABLE**

Issue: <https://github.com/paul-buerkner/brms/issues/452>. Exposure: 1 deposit at
tier 3.

Reproducer (as quoted; it fits five Stan models, abbreviated):

```r
my_IQ_model <- bf(IQ ~ 1 + mi(w.being)) + bf(w.being | mi() ~ 1) + set_rescor(FALSE)
e3 <- brm(data = employee %>% mutate(w.being = wbeing), family = gaussian,
          my_IQ_model, chains = 4, cores = 4)    # uses 17 of 20 rows
```

Fixture: `fixtures/brms/issue452_mi_dotted_names.R`, from the fix commit's test
(`tests/testthat/tests.make_standata.R @ 8e8d6d7a`) instead:

```r
dat <- data.frame(y = rnorm(10), x = rnorm(10), g = 1:10); dat$x[c(1, 3, 9)] <- NA
plain  <- make_standata(bf(y ~ mi(x) * g) + bf(x | mi() ~ g) + set_rescor(FALSE), dat)
dat$x.2 <- dat$x
dotted <- make_standata(bf(y ~ mi(x.2) * g) + bf(x.2 | mi() ~ g) + set_rescor(FALSE), dat)
# quantities: N, number and indices of Jmi_* for each
```

Changed: the test shows the dropped rows in the data brms hands to Stan, with no
compiler, and that is the defect. A seed is added, since the test draws
unseeded. `Jmi_*` is read by pattern because the Stan name of a dotted response
is what the fix changed.

Control: with `mi(x)`, all 10 rows were kept and rows 1, 3, 9 were flagged.

Verdict: **UNEVALUABLE**. Both releases build but error on R 4.6:
`is.atomic(cols2remove) is not TRUE`. R 4.4 made `is.atomic(NULL)` false, and
brms of 2018 relies on the old answer. No nearer pair fixes this.

## 7. `markvanderloo/stringdist#47`: JW `p` ignored with one argument: **UNEVALUABLE**

Issue: <https://github.com/markvanderloo/stringdist/issues/47>. Exposure: 3
deposits at tier 2.

Reproducer (as quoted):

```r
stringdist("aap","apen",method="jw",p=0.1)
stringdist("aap","apen",method="jw",p=0)
x <- c("aap","apen")
stringdistmatrix(x,method="jw")
stringdistmatrix(x,method="jw",p=0.1)
stringdistmatrix(x,x,method="jw")
stringdistmatrix(x,x,method="jw",p=0.1)
```

Fixture: `fixtures/stringdist/issue47_jw_single_argument.R`. Every call is
verbatim; each printed `[1, 2]` entry becomes a quantity.

Control: `p = 0.1` changes the Jaro-Winkler distance between "aap" and "apen"
(0.278 vs 0.250 under the current release).

Verdict: **UNEVALUABLE**, 0.9.4.1 → 0.9.4.2. 0.9.4.1 builds but errors at run
time on R 4.6: `VECTOR_ELT() can only be applied to a 'list', not a 'character'`.
That is a runtime type check R has added since.

## 8–12. Never built: **UNEVALUABLE**

For these five, no release within three of the fix on the before side compiles
against R 4.6. The R C API removed the `Calloc` remapping (msm, ergm) and
`ATTRIB` and `DOUBLE_EPS` (xts, spdep). The fixtures are written and were run
against the current release, so they execute. They are ready for a period-R run
or a compatibility shim. Both of those are your decision, not mine.

| candidate | fixture | from | changed | control | stepped past |
|---|---|---|---|---|---|
| [`chjackson/msm#91`](https://github.com/chjackson/msm/issues/91) | `fixtures/msm/issue91_simfitted_censor.R` | test `tests/testthat/test_simul.R @ a29de0b0` (`psorc$state[2] <- 99; msm(..., censor = 99); set.seed(1); simfitted.msm(psorc.msm)$state[2]`) | `psor.q` taken from msm's `?psor` example, since the test file does not define it; each `expect_equal` becomes a value and its expected value | one psor observation censored and `msm(censor = 99)` fitted it | 1.7.1, 1.7, 1.6.9: `Calloc` |
| [`statnet/ergm#347`](https://github.com/statnet/ergm/issues/347) | `fixtures/ergm/issue347_gof_distance.R` | reproducer (`ergm(flomarriage ~ edges + kstar(2)); gof(gest, GOF = ~distance)`) | seeds added; simulated mean and sd per distance; comparators: coefficients and a degree gof | gof simulated more than one network and tabulated distances | 4.0.1, 4.0.0, 3.11.0: `Calloc` |
| [`joshuaulrich/xts#359`](https://github.com/joshuaulrich/xts/issues/359) | `fixtures/xts/issue359_zero_width_class.R` | reproducer (`class(object) <- c("custom", "xts", "zoo"); class(object[,0])`) | `class()` becomes inherits-custom and the class count; one-column subset as comparator | object carried "custom" and `object[, 0]` has zero columns | 0.12.1, 0.12-0, 0.11-2: `ATTRIB` |
| [`joshuaulrich/xts#392`](https://github.com/joshuaulrich/xts/issues/392) | `fixtures/xts/issue392_split_names.R` | test `inst/tinytest/test-split.R @ a106f6f5` (`.xts(1:3, c(1632481200, 1633042800, 1635724800), tzone = "Europe/Berlin")`, `names(split(x_tz, "months"))`) | names parsed back to yearmon/yearqtr; session TZ and locale fixed | an index time falls in different months in GMT and Berlin | 0.13.0, 0.12.2, 0.12.1: `ATTRIB` |
| [`r-spatial/spdep#74`](https://github.com/r-spatial/spdep/issues/74) | `fixtures/spdep/issue74_localc_perm_multivariate.R` | reproducer (`localC_perm(list(g$Crime_pers, g$Crime_prop), nb2listw(poly2nb(Guerry::gfrance85)))`) | **Judgment call:** Guerry is not installed, so spData's Columbus (CRIME, INC) is used, read from `shapes/columbus.gpkg` because spData 2.x ships no shapefile; seed added; `alternative = "two.sided"` stated, because 1.2-2 changed the default; univariate comparator. 1.2-2 rewrote `localC_perm`, so even a clean run may move for reasons beyond this defect | x is a two-variable list and `localC_perm`'s statistic equals `localC`'s | 1.2-1, 1.1-13, 1.1-12: `DOUBLE_EPS` |

---

## Skipped: 27 of the 39

| reason | n | candidates |
|---|---|---|
| not confirmed by a maintainer (`confirmed: none`) | 13 | raster#161, ggmap#32, gsynth#102, arm#3, R2jags#16, questionr#108, arm#20, raster#218, ordinal#38, DescTools#120, broom.mixed#125, factoextra#274, fastLink#22 |
| fix merged but not in a release yet (`unreleased`) | 7 | PanelMatch#143, Synth#4, rdrobust#25, PanelMatch#142, lme4#1013, Synth#3, sensemakr#62 |
| no fix linked (`no-fix-linked`) | 2 | memisc#21, stringdist#17 |
| issue still open | 1 | broom.mixed#141 |
| fix release unknown | 1 | miceadds#16 |
| no reproducer, and the fix commit adds no test | 3 | sjlabelled#37 (`b234b964` touches R/ and NEWS only), sjmisc#35 (`c03b2deb`), sjmisc#57 (`71641243`) |

The seven `unreleased` candidates are the PRD's "open bug" route (current release
against the fix branch). That route is not built here.
