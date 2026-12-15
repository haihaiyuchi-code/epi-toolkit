# EpiToolkit

A small, dependency-free Python toolkit of epidemiology and preventive-medicine
calculators for students and public-health practitioners. Every formula is
auditable in one file, inputs are validated, and results come back as plain
numbers or dictionaries — no black box.

## Why

Coursework and field work keep needing the same handful of calculations:
incidence, prevalence, risk and odds ratios with confidence intervals,
screening-test performance, sample size for a proportion, and NNT. Spreadsheets
hide the formula; heavy statistics packages are overkill. EpiToolkit is the
middle ground: `pip`-free, readable, tested.

## Install

```bash
git clone https://github.com/haihaiyuchi-code/epi-toolkit.git
cd epi-toolkit
python3 -m pytest -q   # optional, runs the test suite
```

Requires Python 3.10+. No third-party runtime dependencies.

## Usage

```python
from epi_toolkit import risk_ratio, sample_size_proportion, sensitivity

risk_ratio(20, 80, 10, 90)
# {'risk_ratio': 2.0, 'ci_low': 0.986..., 'ci_high': 4.056..., 'confidence': 0.95}

sample_size_proportion(p=0.5, margin=0.05)        # 385
sample_size_proportion(0.5, 0.05, population=1000) # finite-population correction
sensitivity(tp=90, fn=10)                          # 0.9
```

## Calculators

| Function | What it computes |
| --- | --- |
| `bmi(weight_kg, height_m)` | Body-mass index |
| `incidence_rate(new_cases, person_time, per=1000)` | Incidence per 1,000 person-time |
| `prevalence(existing_cases, population, per=100)` | Prevalence (%) |
| `risk_ratio(a, b, c, d)` | Risk ratio with 95% CI (2×2 table) |
| `odds_ratio(a, b, c, d)` | Odds ratio with 95% CI |
| `sensitivity / specificity / ppv / npv` | Screening-test performance |
| `sample_size_proportion(p, margin, ...)` | Survey sample size, optional FPC |
| `number_needed_to_treat(control, treated)` | NNT from absolute risk reduction |

A browser version with the same calculators lives in `index.html` — open it
locally or via GitHub Pages, no server needed.

## Database

`epi_db.py` adds a SQLite store for anonymised survey aggregates (cases +
population per survey/region/year — no personal records), with upsert and
prevalence lookup:

```python
from epi_db import EpiDatabase
with EpiDatabase("epi.db") as db:
    db.add_survey("hypertension", 2026, cases=250, population=1000, region="Qingdao")
    db.prevalence("hypertension", 2026, "Qingdao")  # 25.0
```

## Roadmap

- [ ] Attributable risk and population attributable fraction
- [ ] Direct age-standardised rates
- [ ] Chi-square and Fisher exact tests for 2×2 tables
- [ ] Chinese / English bilingual web UI

Issues and pull requests are welcome — especially worked examples from real
coursework that can become tests.

## License

MIT. See [LICENSE](LICENSE).
