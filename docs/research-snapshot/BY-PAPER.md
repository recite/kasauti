# Bug record, inverted by replication archive

152 archive(s) contain a script matching some bug's conditions
probe; 92 were published while a matching bug was live.

Membership of a window is necessary, not sufficient. The archive also had
to hit the triggering condition at runtime, which no static check can
establish -- and an archive published shortly after a fix was very likely
*analysed* before it, so the window errs in both directions.

| archive | published | journal | bugs | in window |
|---|---|---|---|---|
| [dataverse/1QFIA1](https://doi.org/10.7910/DVN/1QFIA1)  | 2023-01-16 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/1XXCAU](https://doi.org/10.7910/DVN/1XXCAU)  | 2026-07-06 | restat | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [dataverse/28HGPY](https://doi.org/10.7910/DVN/28HGPY)  | 2020-06-01 | polbehavior | `r/mgcv/1.9-0-multinom-variance` | 1 |
| [dataverse/29205](https://doi.org/10.7910/DVN/29205)  | 2015-02-23 | jop | `r/arm/pr51-display-glmer-residual`, `r/arm/pr52-mermod-dic` | 2 |
| [dataverse/29259](https://doi.org/10.7910/DVN/29259)  | 2015-02-27 | jop | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr48-sim-glm-nsims-1`, `r/arm/pr40-bayesglm-aic-trials` | 3 |
| [dataverse/29488](https://doi.org/10.7910/DVN/29488)  | 2015-03-19 | pan | `r/arm/pr51-display-glmer-residual`, `r/arm/pr52-mermod-dic` | 2 |
| [dataverse/2CS1VF](https://doi.org/10.7910/DVN/2CS1VF)  | 2018-05-01 | jop | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr45-bayesglm-control-maxit` | 2 |
| [dataverse/2UOU0S](https://doi.org/10.7910/DVN/2UOU0S)  | 2021-11-29 | IOJ | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/3YFBR8](https://doi.org/10.7910/DVN/3YFBR8)  | 2021-12-09 | jop | `r/lfe/2.5-multiway-cluster-psdef`, `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/4EXGTC](https://doi.org/10.7910/DVN/4EXGTC)  | 2025-08-26 | qje | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/4QQHW7](https://doi.org/10.7910/DVN/4QQHW7)  | 2024-06-11 | jop | `r/plm/pr78-within-weights-coef` | 1 |
| [dataverse/5KDUTD](https://doi.org/10.7910/DVN/5KDUTD)  | 2020-12-21 | jop | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/5LF2EU](https://doi.org/10.7910/DVN/5LF2EU)  | 2025-12-31 | polbehavior | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/5XG84N](https://doi.org/10.7910/DVN/5XG84N)  | 2022-04-27 | jop | `r/plm/pr78-within-weights-coef` | 1 |
| [dataverse/6EYRJG](https://doi.org/10.7910/DVN/6EYRJG)  | 2023-07-31 | pan | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr40-bayesglm-aic-trials` | 2 |
| [dataverse/7U5KEJ](https://doi.org/10.7910/DVN/7U5KEJ)  | 2025-08-05 | pan | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/8EEJTX](https://doi.org/10.7910/DVN/8EEJTX)  | 2024-07-18 | lsq | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/8JW4Q7](https://doi.org/10.7910/DVN/8JW4Q7)  | 2018-04-09 | jop | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/914AN0](https://doi.org/10.7910/DVN/914AN0)  | 2024-10-15 | IOJ | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/9I0LRQ](https://doi.org/10.7910/DVN/9I0LRQ)  | 2023-07-14 | pan | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr41-bayesglm-na-action` | 2 |
| [dataverse/9VFEDO](https://doi.org/10.7910/DVN/9VFEDO)  | 2025-11-30 | jop | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/9WWZBF](https://doi.org/10.7910/DVN/9WWZBF)  | 2025-08-26 | qje | `r/fixest/0.10.4-fixef-three-way`, `r/fixest/pr705-fixef-digit-labels` | 1 |
| [dataverse/ASSC0Y](https://doi.org/10.7910/DVN/ASSC0Y)  | 2016-03-11 | PSRM | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/AZKOHZ](https://doi.org/10.7910/DVN/AZKOHZ)  | 2022-03-17 | researchandpolitics | `r/arm/pr29-bayespolr-scaled` | 1 |
| [dataverse/BGPCY0](https://doi.org/10.7910/DVN/BGPCY0)  | 2025-11-22 | jpipe | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/BQMLQW](https://doi.org/10.7910/DVN/BQMLQW)  | 2017-03-15 | pan | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/CJDTQZ](https://doi.org/10.7910/DVN/CJDTQZ)  | 2021-11-22 | PSRM | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/CJIZGS](https://doi.org/10.7910/DVN/CJIZGS)  | 2023-06-12 | researchandpolitics | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/CTGKEJ](https://doi.org/10.7910/DVN/CTGKEJ)  | 2023-07-28 | the_review | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/CXAVEF](https://doi.org/10.7910/DVN/CXAVEF)  | 2023-10-05 | jop | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/CYGMLQ](https://doi.org/10.7910/DVN/CYGMLQ)  | 2023-06-12 | perspectives | `r/lme4/pr1024-zero-weights`, `r/plm/pr78-within-weights-coef` | 2 |
| [dataverse/CZBABT](https://doi.org/10.7910/DVN/CZBABT)  | 2021-12-14 | PSRM | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/DBNBEU](https://doi.org/10.7910/DVN/DBNBEU)  | 2020-09-01 | jop | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/DHRH5Y](https://doi.org/10.7910/DVN/DHRH5Y)  | 2025-03-07 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/DS9KHC](https://doi.org/10.7910/DVN/DS9KHC)  | 2024-04-30 | jop | `r/CBPS/pr32-single-covariate-names` | 1 |
| [dataverse/EAYHSN](https://doi.org/10.7910/DVN/EAYHSN)  | 2020-05-17 | jop | `r/arm/pr51-display-glmer-residual`, `r/arm/pr52-mermod-dic` | 2 |
| [dataverse/EXE7CK](https://doi.org/10.7910/DVN/EXE7CK)  | 2025-09-03 | JPE | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/GBWB8I](https://doi.org/10.7910/DVN/GBWB8I)  | 2022-01-31 | PSRM | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/GRARW6](https://doi.org/10.7910/DVN/GRARW6)  | 2025-02-03 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/GTHIBR](https://doi.org/10.7910/DVN/GTHIBR)  | 2025-05-23 | PSRM | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/HMVALS](https://doi.org/10.7910/DVN/HMVALS)  | 2018-07-18 | cjip | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr42-bayesglm-zero-weights` | 2 |
| [dataverse/I8B3VS](https://doi.org/10.7910/DVN/I8B3VS)  | 2024-08-02 | the_review | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/IH7ICK](https://doi.org/10.7910/DVN/IH7ICK)  | 2021-04-08 | pan | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/IP6B94](https://doi.org/10.7910/DVN/IP6B94)  | 2023-05-02 | JAERE | `r/lfe/2.5-multiway-cluster-psdef`, `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/ITBVI2](https://doi.org/10.7910/DVN/ITBVI2)  | 2022-03-14 | BJPolS | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/JFTWG3](https://doi.org/10.7910/DVN/JFTWG3)  | 2024-04-11 | JAERE | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/JGU9X5](https://doi.org/10.7910/DVN/JGU9X5)  | 2019-04-25 | PSRM | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/JRYGFP](https://doi.org/10.7910/DVN/JRYGFP)  | 2022-09-21 | IOJ | `r/arm/pr41-bayesglm-unused-levels` | 1 |
| [dataverse/KCMSB0](https://doi.org/10.7910/DVN/KCMSB0)  | 2021-06-25 | ps | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/KRMMS7](https://doi.org/10.7910/DVN/KRMMS7)  | 2026-05-19 | qje | `r/plm/pr78-within-weights-coef` | 1 |
| [dataverse/KSTD9J](https://doi.org/10.7910/DVN/KSTD9J)  | 2021-07-08 | the_review | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/LCVHJU](https://doi.org/10.7910/DVN/LCVHJU)  | 2025-03-06 | jop | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/LIIHNH](https://doi.org/10.7910/DVN/LIIHNH)  | 2025-04-22 | perspectives | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/LMBY8P](https://doi.org/10.7910/DVN/LMBY8P)  | 2025-02-28 | the_review | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/LXGDWZ](https://doi.org/10.7910/DVN/LXGDWZ)  | 2022-04-22 | pan | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/M3YRVZ](https://doi.org/10.7910/DVN/M3YRVZ)  | 2026-04-09 | isq | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/MCM0AX](https://doi.org/10.7910/DVN/MCM0AX)  | 2025-05-09 | PSRM | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/MQELVF](https://doi.org/10.7910/DVN/MQELVF)  | 2025-01-30 | BJPolS | `r/plm/pr78-within-weights-coef` | 1 |
| [dataverse/NDTGKY](https://doi.org/10.7910/DVN/NDTGKY)  | 2026-06-20 | pan | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/NNAVTE](https://doi.org/10.7910/DVN/NNAVTE)  | 2023-01-23 | polbehavior | `r/arm/pr52-mermod-dic` | 1 |
| [dataverse/OVMN95](https://doi.org/10.7910/DVN/OVMN95)  | 2024-04-10 | jlc | `r/CBPS/pr32-single-covariate-names` | 1 |
| [dataverse/PYXNDA](https://doi.org/10.7910/DVN/PYXNDA)  | 2025-06-20 | jop | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/QPQUW5](https://doi.org/10.7910/DVN/QPQUW5)  | 2021-01-30 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/QPU5ZH](https://doi.org/10.7910/DVN/QPU5ZH)  | 2026-04-02 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/QWSLYN](https://doi.org/10.7910/DVN/QWSLYN)  | 2023-10-28 | jop | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/R1PCY6](https://doi.org/10.7910/DVN/R1PCY6)  | 2025-03-01 | qje | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [dataverse/R6ABJ2](https://doi.org/10.7910/DVN/R6ABJ2)  | 2025-12-17 | BJPolS | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [dataverse/RBXLI0](https://doi.org/10.7910/DVN/RBXLI0)  | 2025-03-24 | BJPolS | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/RMXATJ](https://doi.org/10.7910/DVN/RMXATJ)  | 2022-12-21 | PSRM | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/RY2CVR](https://doi.org/10.7910/DVN/RY2CVR)  | 2025-09-03 | JPE | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [dataverse/RZVMJW](https://doi.org/10.7910/DVN/RZVMJW)  | 2022-03-29 | the_review | `r/lfe/2.5-multiway-cluster-psdef`, `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/SLYEUJ](https://doi.org/10.7910/DVN/SLYEUJ)  | 2020-12-03 | xps | `r/CBPS/pr32-single-covariate-names` | 1 |
| [dataverse/SWHIKY](https://doi.org/10.7910/DVN/SWHIKY)  | 2022-10-28 | the_review | `r/CBPS/pr32-single-covariate-names` | 1 |
| [dataverse/SYNIET](https://doi.org/10.7910/DVN/SYNIET)  | 2023-02-09 | PSRM | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/TFV3WH](https://doi.org/10.7910/DVN/TFV3WH)  | 2020-05-11 | PSRM | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr40-bayesglm-aic-trials` | 2 |
| [dataverse/TK5OXJ](https://doi.org/10.7910/DVN/TK5OXJ)  | 2025-07-23 | perspectives | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/TMYUPY](https://doi.org/10.7910/DVN/TMYUPY)  | 2024-01-17 | restat | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/TW0LBD](https://doi.org/10.7910/DVN/TW0LBD)  | 2026-02-10 | jop | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [dataverse/UDVEXN](https://doi.org/10.7910/DVN/UDVEXN)  | 2016-07-12 | jop | `r/arm/pr52-mermod-dic` | 1 |
| [dataverse/UPL4TT](https://doi.org/10.7910/DVN/UPL4TT)  | 2020-11-19 | pan | `r/arm/pr29-bayespolr-scaled`, `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr46-bayesglm-gaussian-scaling` | 3 |
| [dataverse/VMFSOZ](https://doi.org/10.7910/DVN/VMFSOZ)  | 2025-11-06 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/XFNP4H](https://doi.org/10.7910/DVN/XFNP4H)  | 2025-11-30 | jop | `r/wru/pr183-impute-loop` | 1 |
| [dataverse/XPRQWH](https://doi.org/10.7910/DVN/XPRQWH)  | 2016-10-12 | internationalinteractions | `r/arm/pr39-standardize-environment` | 1 |
| [dataverse/Y7EIEC](https://doi.org/10.7910/DVN/Y7EIEC)  | 2023-09-05 | BJPolS | `r/lme4/pr1024-zero-weights` | 1 |
| [dataverse/Y9YHPL](https://doi.org/10.7910/DVN/Y9YHPL)  | 2025-07-08 | jop | `r/arm/pr51-display-glmer-residual`, `r/arm/pr52-mermod-dic` | 2 |
| [dataverse/ZW46YI](https://doi.org/10.7910/DVN/ZW46YI)  | 2024-03-11 | securitystudies | `r/arm/pr41-bayesglm-unused-levels`, `r/arm/pr40-bayesglm-aic-trials` | 2 |
| [zenodo/13845033](https://doi.org/10.5281/zenodo.13845033)  | 2024-09-26 | Review of Economic Studies | `r/fastLink/pr88-getMatches-single-col` | 1 |
| [zenodo/15814459](https://doi.org/10.5281/zenodo.15814459)  | 2025-07-28 | Review of Economic Studies | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [zenodo/15853590](https://doi.org/10.5281/zenodo.15853590)  | 2025-07-10 | Journal of the European Economic Association | `r/fixest/0.10.4-fixef-three-way`, `r/fixest/pr705-fixef-digit-labels` | 1 |
| [zenodo/16614282](https://doi.org/10.5281/zenodo.16614282)  | 2025-07-30 | Review of Economic Studies | `r/fixest/0.10.4-fixef-three-way`, `r/fixest/pr705-fixef-digit-labels` | 1 |
| [zenodo/20021422](https://doi.org/10.5281/zenodo.20021422)  | 2026-05-04 | Review of Economic Studies | `r/fixest/pr705-fixef-digit-labels` | 1 |
| [zenodo/7506459](https://doi.org/10.5281/zenodo.7506459)  | 2022-07-15 | Review of Economic Studies | `r/fixest/pr703-r2-iv-weights` | 1 |
| [dataverse/0TBFD4](https://doi.org/10.7910/DVN/0TBFD4)  | 2023-05-08 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/3GWZ9J](https://doi.org/10.7910/DVN/3GWZ9J)  | 2019-11-28 | lsq | `r/plm/1.5-13-vcovhc-white-singleton` | 0 |
| [dataverse/3Q6NST](https://doi.org/10.7910/DVN/3Q6NST)  | 2024-05-22 | perspectives | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/3RF1X0](https://doi.org/10.7910/DVN/3RF1X0)  | 2019-10-21 | BJPolS | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/4IVAV2](https://doi.org/10.7910/DVN/4IVAV2)  | 2024-03-07 | JAERE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/4NUQE3](https://doi.org/10.7910/DVN/4NUQE3)  | 2023-06-06 | JPE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/6NDYHC](https://doi.org/10.7910/DVN/6NDYHC)  | 2018-03-04 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/7C5RYJ](https://doi.org/10.7910/DVN/7C5RYJ)  | 2023-01-20 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/AJ7LEB](https://doi.org/10.7910/DVN/AJ7LEB)  | 2021-03-10 | PSRM | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/BTYHKP](https://doi.org/10.7910/DVN/BTYHKP)  | 2023-10-26 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/BZWANC](https://doi.org/10.7910/DVN/BZWANC)  | 2021-05-18 | JAERE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/C07GZB](https://doi.org/10.7910/DVN/C07GZB)  | 2021-11-15 | rfs | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/CKVSTB](https://doi.org/10.7910/DVN/CKVSTB)  | 2023-01-25 | isec | `r/sandwich/3.0-2-vcovcl-hc2-glm` | 0 |
| [dataverse/CNQUN3](https://doi.org/10.7910/DVN/CNQUN3)  | 2019-08-02 | JAERE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/CTTSDM](https://doi.org/10.7910/DVN/CTTSDM)  | 2025-05-02 | world-politics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/CWAOGP](https://doi.org/10.7910/DVN/CWAOGP)  | 2021-01-05 | cps | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/DO43V5](https://doi.org/10.7910/DVN/DO43V5)  | 2018-01-08 | the_review | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/ECPIYP](https://doi.org/10.7910/DVN/ECPIYP)  | 2020-05-29 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/EFVLUL](https://doi.org/10.7910/DVN/EFVLUL)  | 2024-07-16 | rfs | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/EHWM14](https://doi.org/10.7910/DVN/EHWM14)  | 2019-07-24 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/FVCGN8](https://doi.org/10.7910/DVN/FVCGN8)  | 2024-04-15 | the_review | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/GEZMQL](https://doi.org/10.7910/DVN/GEZMQL)  | 2022-11-08 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/GKLU6G](https://doi.org/10.7910/DVN/GKLU6G)  | 2026-01-09 | rfs | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/GKVOHY](https://doi.org/10.7910/DVN/GKVOHY)  | 2024-03-13 | rfs | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/HCEPLX](https://doi.org/10.7910/DVN/HCEPLX)  | 2022-02-09 | cps | `r/plm/1.5-13-vcovhc-white-singleton` | 0 |
| [dataverse/HGBOKF](https://doi.org/10.7910/DVN/HGBOKF)  | 2019-07-22 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/HWVUER](https://doi.org/10.7910/DVN/HWVUER) Do Politically Irrelevant Events Cause Conflict? The Cross-continental | 2022-07-28 | IOJ | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/LKWJ0T](https://doi.org/10.7910/DVN/LKWJ0T)  | 2024-04-23 | qje | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/LV2HKD](https://doi.org/10.7910/DVN/LV2HKD)  | 2025-05-31 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/MYF97D](https://doi.org/10.7910/DVN/MYF97D)  | 2020-02-11 | the_review | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/N2XICI](https://doi.org/10.7910/DVN/N2XICI)  | 2024-08-02 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/O9SUR0](https://doi.org/10.7910/DVN/O9SUR0)  | 2026-03-09 | perspectives | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/P07AMQ](https://doi.org/10.7910/DVN/P07AMQ)  | 2026-01-31 | PSRM | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/PVGEM8](https://doi.org/10.7910/DVN/PVGEM8)  | 2026-01-18 | jop | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/QCWHJD](https://doi.org/10.7910/DVN/QCWHJD)  | 2025-10-13 | JAERE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/QLG842](https://doi.org/10.7910/DVN/QLG842)  | 2020-12-14 | IOJ | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/R6XKG1](https://doi.org/10.7910/DVN/R6XKG1)  | 2024-05-20 | JAERE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/RGMV5E](https://doi.org/10.7910/DVN/RGMV5E)  | 2021-02-17 | restat | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/RQRM1G](https://doi.org/10.7910/DVN/RQRM1G)  | 2026-04-23 | JPE | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/SSFKKG](https://doi.org/10.7910/DVN/SSFKKG)  | 2025-02-11 | JPE_Microeconomics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/TAQCKK](https://doi.org/10.7910/DVN/TAQCKK)  | 2025-10-06 | the_review | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/UJZY4C](https://doi.org/10.7910/DVN/UJZY4C)  | 2021-02-11 | IOJ | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/UNKWEP](https://doi.org/10.7910/DVN/UNKWEP)  | 2024-11-22 | JPE_Microeconomics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/UVQH0Y](https://doi.org/10.7910/DVN/UVQH0Y)  | 2026-03-23 | raps | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/VTJQLK](https://doi.org/10.7910/DVN/VTJQLK)  | 2025-05-30 | PSRM | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/VW1GDD](https://doi.org/10.7910/DVN/VW1GDD)  | 2021-10-15 | the_review | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/WRVUOT](https://doi.org/10.7910/DVN/WRVUOT)  | 2017-06-06 | BJPolS | `r/plm/1.5-13-vcovhc-white-singleton` | 0 |
| [dataverse/WSNNIE](https://doi.org/10.7910/DVN/WSNNIE)  | 2025-03-07 | BJPolS | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/X0NJLX](https://doi.org/10.7910/DVN/X0NJLX)  | 2021-08-07 | qje | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/X2JKHN](https://doi.org/10.7910/DVN/X2JKHN)  | 2024-04-16 | world-politics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/XCIXZB](https://doi.org/10.7910/DVN/XCIXZB)  | 2021-02-22 | cps | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/XWIS3H](https://doi.org/10.7910/DVN/XWIS3H)  | 2023-10-10 | restat | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [dataverse/YPON2J](https://doi.org/10.7910/DVN/YPON2J)  | 2020-11-14 | lsq | `r/plm/1.5-13-vcovhc-white-singleton` | 0 |
| [dataverse/ZNOX0G](https://doi.org/10.7910/DVN/ZNOX0G)  | 2021-10-25 | restat | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/10020030](https://doi.org/10.5281/zenodo.10020030)  | 2023-10-15 | Review of Economic Studies | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/13765850](https://doi.org/10.5281/zenodo.13765850)  | 2024-09-15 | Econometrica; Quantitative Economics; Theoretical Economics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/15191154](https://doi.org/10.5281/zenodo.15191154)  | 2025-04-10 | Econometrica; Quantitative Economics; Theoretical Economics | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/16895137](https://doi.org/10.5281/zenodo.16895137)  | 2025-11-28 | Review of Economic Studies | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/17589098](https://doi.org/10.5281/zenodo.17589098)  | 2025-11-12 | Economic Journal | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
| [zenodo/4433429](https://doi.org/10.5281/zenodo.4433429)  | 2021-01-12 | Review of Economic Studies | `r/lfe/2.5-multiway-cluster-psdef` | 0 |
