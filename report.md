# A/B Test of a Campus Event Registration Page

## Objective
Compare two page versions using fictional independent-group visitor data and assess registration completion.

## Analysis plan (specified before calculating results)
- **Population:** eligible visitors assigned to exactly one version.
- **Groups:** independent; each unique visitor appears once, in A or B.
- **Completion event:** `registration_completed=True`, meaning successful form submission and arrival at the registration confirmation state.
- **Primary metric:** completed registrations divided by eligible visitors.
- **Absolute improvement:** Version B rate minus Version A rate, expressed in percentage points.
- **Relative improvement:** (B rate − A rate) / A rate × 100%.
- **Statistical test:** two-sided two-proportion z-test with α = 0.05.
- **Decision rule:** p < 0.05 indicates statistical significance. Effect size and statistical evidence are reported separately.

## Results

| Metric | Version A | Version B |
|---|---:|---:|
| Eligible visitors | 150 | 150 |
| Completed registrations | 45 | 60 |
| Completion rate | 30.0% | 40.0% |

- **Absolute improvement:** +10.00 percentage points.
- **Relative improvement:** +33.33% compared with Version A.
- **Statistical evidence:** The two-sided z-test result is recorded in `outputs/verification.log`. The observed lift does not automatically mean the result is statistically significant; apply the pre-defined p < 0.05 rule.

## Interpretation
Version B has a higher observed completion rate in this synthetic sample. The absolute and relative improvements describe the magnitude of the observed difference, while the p-value describes the statistical evidence against equal conversion rates. Refer to the verification log for the exact z-statistic and p-value.

## Limitations
- Data are fictional and deterministic, not actual campus visitors.
- The analysis assumes independent assignment and one row per visitor.
- The two-proportion z-test is an approximation; no confidence interval, power analysis, guardrail metric, or multiple-comparison adjustment is included.
- A real experiment should predefine eligibility, random assignment, sample size, duration, and data-quality checks.
