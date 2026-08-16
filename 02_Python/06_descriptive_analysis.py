import pandas as pd
import numpy as np

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("DESCRIPTIVE STATISTICAL ANALYSIS")
print("=" * 70)

# -------------------------------------------------------------------
# 1. READ STATISTICAL DATASET
# -------------------------------------------------------------------

input_file = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_workforce_statistical_dataset.csv"

output_summary = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_workforce_descriptive_statistics.csv"

output_corr = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_workforce_correlation_matrix.csv"

print("\nReading statistical dataset...")

df = pd.read_csv(input_file)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df.columns):,}")

# -------------------------------------------------------------------
# 2. DESCRIPTIVE STATISTICS
# -------------------------------------------------------------------

print("\nDescriptive statistics")
print("-" * 70)

numeric_variables = [
    "agea",
    "age_squared",
    "eduyrs",
    "hinctnta",
    "chldhhe",
    "wkhtot",
    "work_hours",
    "wkhct",
    "stflife",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu",
    "trwkcnt",
    "eqwrkbg",
    "eqpaybg",
    "wlespdm",
    "wexashr",
    "iphlppla"
]

numeric_variables = [
    v for v in numeric_variables
    if v in df.columns
]

summary = df[numeric_variables].describe().T

summary["missing"] = df[numeric_variables].isna().sum()

summary["missing_percent"] = (
    df[numeric_variables].isna().mean() * 100
).round(2)

summary = summary[
    [
        "count",
        "missing",
        "missing_percent",
        "mean",
        "std",
        "min",
        "25%",
        "50%",
        "75%",
        "max"
    ]
]

print(summary.to_string())

# -------------------------------------------------------------------
# 3. CATEGORICAL DISTRIBUTIONS
# -------------------------------------------------------------------

categorical_variables = [
    "gndr",
    "female",
    "employed",
    "pdwrk",
    "emplrel",
    "wrkctra",
    "tporgwk",
    "njbspv",
    "isco08"
]

print("\nCategorical variable distributions")
print("-" * 70)

for var in categorical_variables:

    if var not in df.columns:
        continue

    print(f"\n{var}")
    print(df[var].value_counts(dropna=False).head(20).to_string())

# -------------------------------------------------------------------
# 4. CORE OUTCOME DISTRIBUTIONS
# -------------------------------------------------------------------

outcomes = [
    "stflife",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu"
]

print("\nCore outcome distributions")
print("-" * 70)

for var in outcomes:

    if var not in df.columns:
        continue

    print(f"\n{var}")
    print(df[var].value_counts(dropna=False).sort_index().to_string())

# -------------------------------------------------------------------
# 5. CORRELATION ANALYSIS
# -------------------------------------------------------------------

print("\nCorrelation analysis")
print("-" * 70)

correlation_variables = [
    "agea",
    "eduyrs",
    "hinctnta",
    "wkhtot",
    "work_hours",
    "stflife",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu",
    "trwkcnt",
    "eqwrkbg",
    "eqpaybg",
    "wlespdm",
    "wexashr",
    "iphlppla"
]

correlation_variables = [
    v for v in correlation_variables
    if v in df.columns
]

correlation_matrix = df[
    correlation_variables
].corr(method="pearson")

print(correlation_matrix.round(3).to_string())

# -------------------------------------------------------------------
# 6. CORRELATIONS WITH LIFE SATISFACTION
# -------------------------------------------------------------------

print("\nCorrelations with life satisfaction")
print("-" * 70)

if "stflife" in correlation_matrix.columns:

    life_corr = (
        correlation_matrix["stflife"]
        .drop("stflife")
        .sort_values(ascending=False)
    )

    print(life_corr.round(3).to_string())

# -------------------------------------------------------------------
# 7. EXPORT RESULTS
# -------------------------------------------------------------------

summary.to_csv(output_summary)

correlation_matrix.to_csv(output_corr)

print("\n" + "=" * 70)
print("DESCRIPTIVE ANALYSIS COMPLETE")
print("=" * 70)

print("\nDescriptive statistics:")
print(output_summary)

print("\nCorrelation matrix:")
print(output_corr)

print("\nThe UK workforce sample is now statistically profiled.")