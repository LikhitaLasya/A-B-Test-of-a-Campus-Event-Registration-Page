# Week 04 — Campus Registration Page A/B Test

## Contents
- `experiment.csv` — 300 synthetic visitor records (150 per version).
- `analysis.py` — validation, conversion-rate calculations, effect sizes, and two-proportion z-test.
- `report.md` — pre-specified plan, results, interpretation, and limitations.
- `outputs/verification.log` — recorded successful test output.

## Dependencies
Python 3.9+ and pandas.

Install:
```bash
python -m pip install pandas
```

## Run
From this folder:
```bash
python analysis.py
```
The script reads `experiment.csv`, prints the results, and writes `outputs/verification.log`.

## Observations
- Both groups contain 150 eligible unique visitors, exceeding the minimum of 100.
- Completion is defined as a successful registration submission reaching confirmation.
- Version B's observed conversion rate is higher; the report separates absolute lift, relative lift, and statistical evidence.

## Limitations
All data are fictional. The analysis assumes independent groups and unique visitors. Results do not represent a real campus event or real users.
