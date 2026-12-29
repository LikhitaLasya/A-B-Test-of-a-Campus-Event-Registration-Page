"""Campus registration A/B test. Analysis plan is pre-specified below.

Plan: compare independent eligible visitors in A and B; completion means a
successful form submission reaching the registration confirmation state.
Primary metric = completed / eligible. Report B-A in percentage points and
relative change versus A. Use a two-sided two-proportion z-test, alpha=0.05.
Call the difference statistically significant only if p < 0.05.
"""
from pathlib import Path
import math
import pandas as pd

ALPHA = 0.05
ROOT = Path(__file__).parent
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def normal_cdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))

def main():
    df = pd.read_csv(ROOT / "experiment.csv")
    required = {"visitor_id", "variant", "eligible", "registration_completed"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing columns: {sorted(required - set(df.columns))}")
    for col in ["eligible", "registration_completed"]:
        df[col] = df[col].astype(str).str.lower().map({"true": True, "false": False})
        if df[col].isna().any():
            raise ValueError(f"{col} must contain only True/False.")
    if df.visitor_id.duplicated().any():
        raise ValueError("Each visitor must appear only once.")
    eligible = df[df.eligible].copy()
    if set(eligible.variant.unique()) != {"A", "B"}:
        raise ValueError("Expected exactly variants A and B.")
    summary = eligible.groupby("variant").registration_completed.agg(["sum", "count"])
    xa, na = int(summary.loc["A", "sum"]), int(summary.loc["A", "count"])
    xb, nb = int(summary.loc["B", "sum"]), int(summary.loc["B", "count"])
    if min(na, nb) < 100:
        raise ValueError("At least 100 eligible visitors are required per group.")
    ra, rb = xa / na, xb / nb
    absolute_pp = (rb - ra) * 100
    relative_pct = (rb - ra) / ra * 100 if ra else float("inf")
    pooled = (xa + xb) / (na + nb)
    se = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    z = (rb - ra) / se
    p = 2 * (1 - normal_cdf(abs(z)))
    significant = p < ALPHA
    output = f"""A/B TEST VERIFICATION LOG
Eligible visitors: A={na}, B={nb}
Completed registrations: A={xa}, B={xb}
Conversion rates: A={ra:.1%}, B={rb:.1%}
Absolute improvement (B - A): {absolute_pp:+.2f} percentage points
Relative improvement: {relative_pct:+.2f}%
Two-proportion z statistic: {z:.4f}
Two-sided p-value: {p:.6f}
Alpha: {ALPHA}
Statistically significant: {significant}
Validation: PASS (unique independent visitors; minimum group size met)
"""
    print(output)
    (OUT / "verification.log").write_text(output, encoding="utf-8")
    (OUT / "run_output.txt").write_text(output, encoding="utf-8")

if __name__ == "__main__":
    main()
