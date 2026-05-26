# Formula Registry — CFA Level I Quantitative Methods

Master list of all valid formulas organized by reading with prerequisite inheritance. Used for V7 validation: a formula from Reading X is valid in any item for Reading Y if X is a prerequisite of Y (directly or transitively).

---

## Prerequisite Chain

```
R1 (Rates & Returns) → R3, R5
R2 (TVM) → R5, R10
R3 (Statistical Measures) → R4, R5, R7, R8, R9, R10
R4 (Probability Trees) → R5
R5 (Portfolio Math) → standalone
R6 (Simulation Methods) → standalone (uses R3 concepts)
R7 (Estimation & Inference) → R8, R9, R10
R8 (Hypothesis Testing) → R9, R10
R9 (Tests of Independence) → standalone
R10 (Simple Linear Regression) → standalone
R11 (Big Data Techniques) → no formulas (conceptual only)
```

**Inheritance rule:** Any formula from a prerequisite reading is valid in the dependent reading. Transitively: R1 formulas are valid in R5 (R1→R5 direct) and R10 (R1→R3→R10 transitive).

---

## R1 — Rates and Returns

| Formula ID | Formula | Variables |
|---|---|---|
| `holding_period_return` | HPR = (P1 - P0 + D) / P0 | P0 = beginning price, P1 = ending price, D = income |
| `geometric_mean_return` | G = [(1+r1)(1+r2)...(1+rn)]^(1/n) - 1 | ri = period returns |
| `arithmetic_mean_return` | AM = (r1 + r2 + ... + rn) / n | ri = period returns |
| `harmonic_mean` | HM = n / (1/x1 + 1/x2 + ... + 1/xn) | xi = values |
| `money_weighted_return` | Solve: sum CF_t / (1+MWR)^t = 0 | CF_t = cash flows at time t |
| `time_weighted_return` | TWR = [(1+r1)(1+r2)...(1+rn)] - 1 | ri = sub-period returns |
| `continuous_compound_return` | r_c = ln(1 + r_d) | r_d = discrete return |
| `discrete_from_continuous` | r_d = e^(r_c) - 1 | r_c = continuous return |
| `annualized_return` | r_annual = (1 + r_period)^(periods/year) - 1 | |
| `gross_vs_net` | r_net = r_gross - fees - taxes | |

## R2 — Time Value of Money in Finance

| Formula ID | Formula | Variables |
|---|---|---|
| `pv_single_cashflow` | PV = FV / (1+r)^n | FV = future value, r = rate, n = periods |
| `fv_single_cashflow` | FV = PV x (1+r)^n | |
| `pv_annuity` | PV = C x [1 - (1+r)^(-n)] / r | C = periodic payment |
| `fv_annuity` | FV = C x [(1+r)^n - 1] / r | |
| `pv_annuity_due` | PV_due = PV_ordinary x (1+r) | |
| `pv_perpetuity` | PV = C / r | |
| `pv_growing_perpetuity` | PV = D1 / (r - g) | D1 = next period payment, g = growth |
| `ear_from_stated` | EAR = (1 + r_s/m)^m - 1 | r_s = stated rate, m = compounding periods |
| `forward_rate` | (1+S_n)^n = (1+S_{n-1})^{n-1} x (1+f_{n-1,n}) | S = spot rates, f = forward rate |

## R3 — Statistical Measures of Asset Returns

| Formula ID | Formula | Variables |
|---|---|---|
| `population_mean` | mu = sum(xi) / N | N = population size |
| `sample_mean` | x_bar = sum(xi) / n | n = sample size |
| `weighted_mean` | x_w = sum(wi x xi) | wi = weights summing to 1 |
| `population_variance` | sigma^2 = sum(xi - mu)^2 / N | |
| `sample_variance` | s^2 = sum(xi - x_bar)^2 / (n-1) | |
| `standard_deviation` | sigma = sqrt(variance) | |
| `coefficient_of_variation` | CV = s / x_bar | |
| `sharpe_ratio` | Sharpe = (r_p - r_f) / sigma_p | r_f = risk-free rate |
| `percentile_locator` | L = (n+1) x y/100 | y = percentile, n = observations |
| `covariance` | Cov(X,Y) = sum[(xi-x_bar)(yi-y_bar)] / (n-1) | |
| `correlation` | r = Cov(X,Y) / (sx x sy) | |
| `skewness_sample` | Sk = [n/((n-1)(n-2))] x sum[(xi-x_bar)/s]^3 | |
| `kurtosis_excess` | K_excess = K - 3 | K = kurtosis |

## R4 — Probability Trees and Conditional Expectations

| Formula ID | Formula | Variables |
|---|---|---|
| `expected_value` | E(X) = sum(pi x xi) | pi = probability of outcome i |
| `variance_rv` | Var(X) = sum(pi x (xi - E(X))^2) | |
| `addition_rule` | P(A or B) = P(A) + P(B) - P(A and B) | |
| `multiplication_rule` | P(A and B) = P(A|B) x P(B) | |
| `total_probability` | P(A) = sum P(A|Bi) x P(Bi) | Bi = partition |
| `bayes_theorem` | P(B|A) = P(A|B) x P(B) / P(A) | |
| `conditional_expectation` | E(X|A) = sum(xi x P(xi|A)) | |

## R5 — Portfolio Mathematics

| Formula ID | Formula | Variables |
|---|---|---|
| `portfolio_return` | E(Rp) = sum(wi x E(Ri)) | wi = asset weights |
| `portfolio_variance_2asset` | sigma_p^2 = w1^2*sigma1^2 + w2^2*sigma2^2 + 2*w1*w2*Cov(1,2) | |
| `portfolio_sd` | sigma_p = sqrt(portfolio_variance) | |
| `safety_first_ratio` | SFRatio = (E(Rp) - R_L) / sigma_p | R_L = threshold return |
| `covariance_from_correlation` | Cov(1,2) = rho_12 x sigma1 x sigma2 | rho = correlation |

## R7 — Estimation and Inference

| Formula ID | Formula | Variables |
|---|---|---|
| `standard_error` | SE = sigma / sqrt(n) | |
| `confidence_interval_z` | CI = x_bar +/- z_(alpha/2) x SE | |
| `confidence_interval_t` | CI = x_bar +/- t_(alpha/2, df) x SE | df = n-1 |
| `sample_size_ci` | n = (z x sigma / E)^2 | E = margin of error |

## R8 — Hypothesis Testing

| Formula ID | Formula | Variables |
|---|---|---|
| `z_test_statistic` | z = (x_bar - mu_0) / (sigma / sqrt(n)) | mu_0 = hypothesized value |
| `t_test_statistic` | t = (x_bar - mu_0) / (s / sqrt(n)) | df = n-1 |
| `t_test_two_sample` | t = (x1_bar - x2_bar) / sqrt(s1^2/n1 + s2^2/n2) | |
| `chi_square_variance` | chi^2 = (n-1) x s^2 / sigma_0^2 | df = n-1 |
| `f_test` | F = s1^2 / s2^2 | s1 > s2 by convention |
| `power` | Power = 1 - beta | beta = P(Type II error) |

## R9 — Tests of Independence

| Formula ID | Formula | Variables |
|---|---|---|
| `correlation_t_test` | t = r x sqrt(n-2) / sqrt(1-r^2) | df = n-2 |
| `chi_square_independence` | chi^2 = sum[(O-E)^2 / E] | df = (r-1)(c-1) |

## R10 — Simple Linear Regression

| Formula ID | Formula | Variables |
|---|---|---|
| `regression_equation` | Y_hat = b0 + b1*X | b0 = intercept, b1 = slope |
| `slope_coefficient` | b1 = Cov(X,Y) / Var(X) | |
| `intercept` | b0 = Y_bar - b1*X_bar | |
| `r_squared` | R^2 = RSS/TSS = 1 - SSE/TSS | |
| `see` | SEE = sqrt(SSE / (n-2)) | df = n-2 |
| `se_slope` | SE(b1) = SEE / sqrt(sum(Xi - X_bar)^2) | |
| `t_test_slope` | t = b1 / SE(b1) | df = n-2 |
| `f_test_regression` | F = MSR / MSE | df1 = 1, df2 = n-2 |
| `prediction_interval` | PI = Y_hat +/- t x sqrt(SEE^2 x (1 + 1/n + (X-X_bar)^2/sum(Xi-X_bar)^2)) | |

## R11 — Big Data Techniques

No formulas. This reading is entirely conceptual.
