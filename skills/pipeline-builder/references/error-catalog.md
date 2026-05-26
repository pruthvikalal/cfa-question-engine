# Error Catalog — CFA Level I Quantitative Methods

Complete catalog of documented candidate errors, organized by reading. Use catalog IDs (e.g., RR-005) when the distractor maps to a procedural mistake. Use code CT with a one-line description when the distractor exploits a conceptual trap that doesn't fit the catalog.

## Error Codes

| Code | Meaning |
|------|---------|
| FM | Formula Misuse |
| SB | Sign, Basis, or Periodicity Error |
| MS | Method Selection Error |
| OI | Output Interpretation Error |
| AV | Averaging vs Compounding Confusion |
| DF | Degrees of Freedom Error |
| WM | Wrong Metric |
| CT | Conceptual Trap (requires one-line author description) |

---

## R1 — Rates and Returns

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| RR-001 | AV | Multiply instead of compound | Annualizes a periodic return by multiplying (e.g., 4% x 4 = 16%) instead of compounding ((1.04)^4 - 1 = 16.99%). |
| RR-002 | WM | MWR vs TWR confusion | Uses money-weighted return when time-weighted is appropriate, or vice versa. |
| RR-003 | FM | Missing income component | Omits dividend or coupon income from holding period return. |
| RR-004 | SB | Wrong base in HPR | Uses ending value instead of beginning value as the denominator. |
| RR-005 | WM | Arithmetic vs geometric mean | Uses arithmetic mean for compound multi-period returns (geometric correct), or geometric for expected single-period return (arithmetic correct). |
| RR-006 | FM | Continuous compounding error | Confuses e^r - 1 with ln(1+r), or applies wrong direction of conversion. |
| RR-007 | SB | Failure to segment around flows | In TWR, fails to split at each external cash flow date. |
| RR-008 | FM | Interest rate component confusion | Confuses components of required rate of return or adds them incorrectly. |
| RR-009 | AV | Gross vs net return | Fails to subtract fees/costs/taxes when net return is asked. |
| RR-010 | SB | Annualization period error | Uses wrong number of periods when annualizing. |

## R2 — Time Value of Money in Finance

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| TVM-001 | SB | BGN vs END mode | Uses ordinary annuity formula for annuity due, or vice versa. |
| TVM-002 | SB | Sign convention | Does not use opposite signs for inflows and outflows. |
| TVM-003 | SB | P/Y vs C/Y mismatch | Calculator periods-per-year doesn't match compounding frequency. |
| TVM-004 | SB | Periodic vs annual rate | Uses annual rate where periodic is needed, or vice versa. |
| TVM-005 | SB | Off-by-one period | Counts periods incorrectly. |
| TVM-006 | FM | Growing perpetuity D0 vs D1 | Uses current dividend instead of next-period dividend. |
| TVM-007 | FM | Level perpetuity for growing | Omits growth rate from denominator (PV = D/r instead of D/(r-g)). |
| TVM-008 | AV | Stated vs effective rate | Uses nominal rate where effective annual rate is required. |
| TVM-009 | FM | Cash flow additivity violation | Adds cash flows at different time points without discounting. |
| TVM-010 | FM | Forward rate extraction error | Subtracts spot rates instead of using geometric relationship. |

## R3 — Statistical Measures of Asset Returns

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| SM-001 | DF | Population vs sample variance | Divides by n instead of n-1, or vice versa. |
| SM-002 | WM | Wrong mean type | Uses arithmetic mean where geometric or harmonic is correct. |
| SM-003 | FM | Variance vs standard deviation | Reports variance when SD is asked, or vice versa. |
| SM-004 | WM | CV vs Sharpe | Confuses coefficient of variation with Sharpe ratio. |
| SM-005 | OI | Skewness direction | Reverses mean/median/mode ordering for skewed distributions. |
| SM-006 | FM | Percentile interpolation | Misses the +1 in locator formula L = (n+1) x y/100. |
| SM-007 | OI | Kurtosis interpretation | Confuses leptokurtic with platykurtic, or excess vs total kurtosis. |
| SM-008 | OI | Correlation magnitude vs direction | Interprets -0.9 as "weak" because negative. |
| SM-009 | FM | Covariance vs correlation | Fails to divide by product of standard deviations, or vice versa. |

## R4 — Probability Trees and Conditional Expectations

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| PT-001 | FM | Expected value weighting | Uses simple average instead of probability-weighted outcomes. |
| PT-002 | FM | Variance of expected value | Confuses E(X^2) with [E(X)]^2. |
| PT-003 | FM | Bayes' theorem inversion | Confuses P(A|B) with P(B|A) without applying Bayes'. |
| PT-004 | FM | Addition rule omission | Forgets to subtract P(A intersection B) in union formula. |
| PT-005 | OI | Mutually exclusive vs independent | Treats mutually exclusive events as independent. |
| PT-006 | FM | Joint probability under dependence | Computes P(A intersection B) = P(A) x P(B) when not independent. |
| PT-007 | FM | Conditional vs unconditional | Uses unconditional probability where conditional is required. |
| PT-008 | FM | Total probability rule | Fails to correctly apply P(A) = sum P(A|Bi)P(Bi). |

## R5 — Portfolio Mathematics

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| PM-001 | FM | Missing covariance term | Drops 2w1w2Cov(1,2) from portfolio variance. |
| PM-002 | FM | Covariance vs correlation in formula | Plugs correlation where covariance is needed, or vice versa. |
| PM-003 | WM | Safety-first vs Sharpe | Uses risk-free rate instead of threshold return, or vice versa. |
| PM-004 | FM | Portfolio weights error | Weights don't sum to 1.0, or wrong weighting scheme. |
| PM-005 | OI | Diversification benefit interpretation | Assumes diversification eliminates all risk. |
| PM-006 | FM | Shortfall ratio direction | Wrong sign or inverts numerator/denominator. |

## R6 — Simulation Methods

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| SIM-001 | OI | Lognormal vs normal application | Applies normal distribution to asset prices instead of returns. |
| SIM-002 | OI | Monte Carlo vs historical simulation | Confuses the two methods. |
| SIM-003 | MS | Bootstrap vs jackknife | Confuses sampling with replacement vs leave-one-out. |
| SIM-004 | OI | Monte Carlo limitations | Fails to recognize garbage-in-garbage-out limitation. |

## R7 — Estimation and Inference

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| EI-001 | FM | Standard error formula | Forgets sqrt(n) in SE = sigma/sqrt(n). |
| EI-002 | FM | SD vs SE in confidence interval | Uses SD instead of SE for CI width. |
| EI-003 | OI | CLT misapplication | Applies CLT to individual observations, not sample means. |
| EI-004 | MS | t vs z selection | Uses z when population variance is unknown. |
| EI-005 | FM | z for observation vs sample mean | Uses sigma instead of sigma/sqrt(n). |
| EI-006 | SB | One-tail vs two-tail critical | Uses 1.645 where 1.96 is needed, or vice versa. |
| EI-007 | OI | Confidence level vs significance | Treats 95% confidence and 5% significance as different. |
| EI-008 | WM | Sampling method confusion | Confuses stratified with cluster sampling. |

## R8 — Hypothesis Testing

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| HT-001 | OI | Type I / Type II swap | Confuses alpha with beta. |
| HT-002 | SB | One-tail vs two-tail direction | Wrong critical value for test direction. |
| HT-003 | OI | P-value fallacy | Interprets p-value as "probability null is true." |
| HT-004 | OI | "Accept H0" language | Says "accept" instead of "fail to reject." |
| HT-005 | FM | Wrong SE under H0 | Uses sample proportion instead of hypothesized proportion. |
| HT-006 | DF | Wrong degrees of freedom | Uses n instead of n-1, n-2, or n1+n2-2. |
| HT-007 | OI | Power/alpha trade-off | Believes lowering alpha increases power. |
| HT-008 | OI | Statistical vs economic significance | Concludes economic viability from statistical significance alone. |
| HT-009 | MS | Paired vs independent | Uses independent test on paired data, or vice versa. |
| HT-010 | MS | Parametric vs nonparametric selection | Uses parametric test when assumptions violated. |

## R9 — Parametric and Non-Parametric Tests of Independence

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| TI-001 | FM | Correlation t-formula | Misapplies t = r*sqrt(n-2)/sqrt(1-r^2). |
| TI-002 | DF | Correlation test df | Uses n-1 instead of n-2. |
| TI-003 | MS | F-test ordering | Smaller variance in numerator instead of larger. |
| TI-004 | SB | Chi-square formula direction | Puts sigma_0^2 in numerator instead of s^2. |
| TI-005 | OI | Chi-square asymmetry | Fails to use separate upper/lower critical values. |
| TI-006 | DF | Contingency table df | Wrong df: should be (rows-1)(columns-1). |

## R10 — Simple Linear Regression

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| REG-001 | OI | R-squared vs correlation | Confuses R^2 with r. |
| REG-002 | WM | SEE vs SE of slope | Confuses standard error of estimate with SE of coefficient. |
| REG-003 | OI | Slope interpretation | Interprets slope as correlation or confuses units. |
| REG-004 | DF | Slope test df | Uses n-1 instead of n-2. |
| REG-005 | OI | Prediction vs confidence interval | Confuses the two (prediction is wider). |
| REG-006 | OI | Correlation as causation | Infers causal relationship from regression coefficient. |
| REG-007 | OI | Residual plot misinterpretation | Fails to recognize non-random patterns. |
| REG-008 | FM | ANOVA F-statistic | Confuses MSR with MSE in F-ratio, or wrong df. |
| REG-009 | FM | Predicted value extrapolation | Makes predictions outside observed range. |

## R11 — Introduction to Big Data Techniques

| ID | Code | Error Name | What the Candidate Does Wrong |
|---|---|---|---|
| BD-001 | OI | Supervised vs unsupervised | Confuses labeled (prediction) vs unlabeled (pattern discovery). |
| BD-002 | OI | Overfitting | Fails to recognize overfitting pattern. |
| BD-003 | WM | Structured vs unstructured data | Misclassifies data types. |
