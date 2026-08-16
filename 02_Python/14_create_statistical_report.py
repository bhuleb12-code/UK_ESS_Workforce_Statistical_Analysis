import pandas as pd
import os

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("FINAL STATISTICAL REPORT DATASET")
print("=" * 70)

# ----------------------------------------------------------------------
# PATHS
# ----------------------------------------------------------------------

BASE_DIR = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"

DATA_DIR = os.path.join(
    BASE_DIR,
    "03_Data_Processed"
)

REPORT_DIR = os.path.join(
    DATA_DIR,
    "Final_Statistical_Report"
)

os.makedirs(REPORT_DIR, exist_ok=True)

# ----------------------------------------------------------------------
# INPUT FILES
# ----------------------------------------------------------------------

REGRESSION_FILE = os.path.join(
    DATA_DIR,
    "uk_workforce_final_regression_table.csv"
)

MODEL_COMPARISON_FILE = os.path.join(
    DATA_DIR,
    "uk_workforce_model_comparison.csv"
)

DIAGNOSTICS_FILE = os.path.join(
    DATA_DIR,
    "uk_workforce_regression_diagnostics.csv"
)

INTERPRETATION_FILE = os.path.join(
    DATA_DIR,
    "uk_workforce_regression_interpretation.csv"
)

# ----------------------------------------------------------------------
# READ ANALYTICAL OUTPUTS
# ----------------------------------------------------------------------

print()
print("Reading final analytical outputs...")

regression = pd.read_csv(REGRESSION_FILE)
model_comparison = pd.read_csv(MODEL_COMPARISON_FILE)
diagnostics = pd.read_csv(DIAGNOSTICS_FILE)
interpretation = pd.read_csv(INTERPRETATION_FILE)

print(f"Final regression rows : {len(regression)}")
print(f"Model comparison rows : {len(model_comparison)}")
print(f"Diagnostic rows       : {len(diagnostics)}")
print(f"Interpretation rows   : {len(interpretation)}")

# ----------------------------------------------------------------------
# CREATE NUMERIC P-VALUE
# Handles values such as "<0.001"
# ----------------------------------------------------------------------

regression["p_numeric"] = (
    regression["p-value"]
    .astype(str)
    .str.replace("<", "", regex=False)
    .str.strip()
    .astype(float)
)

# ----------------------------------------------------------------------
# 1. FINAL REGRESSION TABLE
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("1. FINAL REGRESSION TABLE")
print("-" * 70)

final_regression = regression.drop(
    columns=["p_numeric"],
    errors="ignore"
)

final_regression_file = os.path.join(
    REPORT_DIR,
    "01_final_regression_table.csv"
)

final_regression.to_csv(
    final_regression_file,
    index=False,
    encoding="utf-8-sig"
)

print("Saved:")
print(final_regression_file)

# ----------------------------------------------------------------------
# 2. MODEL COMPARISON TABLE
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("2. MODEL COMPARISON TABLE")
print("-" * 70)

model_comparison_file = os.path.join(
    REPORT_DIR,
    "02_model_comparison.csv"
)

model_comparison.to_csv(
    model_comparison_file,
    index=False,
    encoding="utf-8-sig"
)

print("Saved:")
print(model_comparison_file)

# ----------------------------------------------------------------------
# 3. REGRESSION DIAGNOSTICS
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("3. REGRESSION DIAGNOSTICS")
print("-" * 70)

diagnostics_file = os.path.join(
    REPORT_DIR,
    "03_regression_diagnostics.csv"
)

diagnostics.to_csv(
    diagnostics_file,
    index=False,
    encoding="utf-8-sig"
)

print("Saved:")
print(diagnostics_file)

# ----------------------------------------------------------------------
# 4. REGRESSION INTERPRETATION
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("4. REGRESSION INTERPRETATION")
print("-" * 70)

interpretation_file = os.path.join(
    REPORT_DIR,
    "04_regression_interpretation.csv"
)

interpretation.to_csv(
    interpretation_file,
    index=False,
    encoding="utf-8-sig"
)

print("Saved:")
print(interpretation_file)

# ----------------------------------------------------------------------
# 5. FINAL MODEL SUMMARY
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("5. FINAL MODEL SUMMARY")
print("-" * 70)

final_model_summary = pd.DataFrame({
    "Metric": [
        "Outcome variable",
        "Model",
        "Sample size",
        "R-squared",
        "Adjusted R-squared",
        "Standard errors",
        "Regression type"
    ],
    "Value": [
        "Satisfaction with life as a whole",
        "Full Core Model",
        987,
        0.1859,
        0.1775,
        "HC3 heteroskedasticity-robust",
        "Ordinary Least Squares (OLS)"
    ]
})

print(final_model_summary.to_string(index=False))

summary_file = os.path.join(
    REPORT_DIR,
    "05_final_model_summary.csv"
)

final_model_summary.to_csv(
    summary_file,
    index=False,
    encoding="utf-8-sig"
)

print()
print("Saved:")
print(summary_file)

# ----------------------------------------------------------------------
# 6. STATISTICALLY SIGNIFICANT PREDICTORS
# p < 0.05
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("6. STATISTICALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

significant = regression[
    regression["p_numeric"] < 0.05
].copy()

# Remove constant/intercept if present
significant = significant[
    ~significant["Predictor"]
    .astype(str)
    .str.lower()
    .isin(["constant", "const", "intercept"])
]

significant_output = significant.drop(
    columns=["p_numeric"],
    errors="ignore"
)

print(significant_output.to_string(index=False))

significant_file = os.path.join(
    REPORT_DIR,
    "06_significant_predictors.csv"
)

significant_output.to_csv(
    significant_file,
    index=False,
    encoding="utf-8-sig"
)

print()
print("Saved:")
print(significant_file)

# ----------------------------------------------------------------------
# 7. NON-STATISTICALLY SIGNIFICANT PREDICTORS
# p >= 0.10
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("7. NON-STATISTICALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

non_significant = regression[
    regression["p_numeric"] >= 0.10
].copy()

non_significant = non_significant[
    ~non_significant["Predictor"]
    .astype(str)
    .str.lower()
    .isin(["constant", "const", "intercept"])
]

non_significant_output = non_significant.drop(
    columns=["p_numeric"],
    errors="ignore"
)

print(non_significant_output.to_string(index=False))

non_significant_file = os.path.join(
    REPORT_DIR,
    "07_non_significant_predictors.csv"
)

non_significant_output.to_csv(
    non_significant_file,
    index=False,
    encoding="utf-8-sig"
)

print()
print("Saved:")
print(non_significant_file)

# ----------------------------------------------------------------------
# 8. MARGINALLY SIGNIFICANT PREDICTORS
# 0.05 <= p < 0.10
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("8. MARGINALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

marginal = regression[
    (regression["p_numeric"] >= 0.05)
    & (regression["p_numeric"] < 0.10)
].copy()

marginal = marginal[
    ~marginal["Predictor"]
    .astype(str)
    .str.lower()
    .isin(["constant", "const", "intercept"])
]

marginal_output = marginal.drop(
    columns=["p_numeric"],
    errors="ignore"
)

print(marginal_output.to_string(index=False))

marginal_file = os.path.join(
    REPORT_DIR,
    "08_marginally_significant_predictors.csv"
)

marginal_output.to_csv(
    marginal_file,
    index=False,
    encoding="utf-8-sig"
)

print()
print("Saved:")
print(marginal_file)

# ----------------------------------------------------------------------
# 9. FINAL CLASSIFICATION CHECK
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("9. FINAL PREDICTOR CLASSIFICATION CHECK")
print("-" * 70)

print()
print(f"Statistically significant predictors : {len(significant_output)}")
print(f"Marginally significant predictors    : {len(marginal_output)}")
print(f"Non-significant predictors           : {len(non_significant_output)}")

total_classified = (
    len(significant_output)
    + len(marginal_output)
    + len(non_significant_output)
)

print(f"Total predictors classified          : {total_classified}")

if total_classified == 10:
    print("Result                              : PASS")
    print("All 10 predictors have been classified correctly.")
else:
    print("Result                              : CHECK")
    print("The predictor classification count does not equal 10.")

# ----------------------------------------------------------------------
# 10. EXPECTED KEY PREDICTORS CHECK
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("10. KEY FINDINGS CHECK")
print("-" * 70)

expected_significant = [
    "Age",
    "Household income decile",
    "Satisfaction with economy",
    "Satisfaction with education"
]

expected_marginal = [
    "Female",
    "Satisfaction with government"
]

expected_non_significant = [
    "Years of education",
    "Employed",
    "Weekly work hours",
    "Satisfaction with democracy"
]

print()
print("Expected statistically significant predictors:")

for predictor in expected_significant:
    if predictor in significant_output["Predictor"].values:
        print(f"  [OK] {predictor}")
    else:
        print(f"  [CHECK] {predictor}")

print()
print("Expected marginally significant predictors:")

for predictor in expected_marginal:
    if predictor in marginal_output["Predictor"].values:
        print(f"  [OK] {predictor}")
    else:
        print(f"  [CHECK] {predictor}")

print()
print("Expected non-statistically significant predictors:")

for predictor in expected_non_significant:
    if predictor in non_significant_output["Predictor"].values:
        print(f"  [OK] {predictor}")
    else:
        print(f"  [CHECK] {predictor}")

# ----------------------------------------------------------------------
# FINAL OUTPUT
# ----------------------------------------------------------------------

print()
print("=" * 70)
print("FINAL STATISTICAL REPORT DATASET COMPLETE")
print("=" * 70)

print()
print("Output directory:")
print(REPORT_DIR)

print()
print("Files created:")
print("1. 01_final_regression_table.csv")
print("2. 02_model_comparison.csv")
print("3. 03_regression_diagnostics.csv")
print("4. 04_regression_interpretation.csv")
print("5. 05_final_model_summary.csv")
print("6. 06_significant_predictors.csv")
print("7. 07_non_significant_predictors.csv")
print("8. 08_marginally_significant_predictors.csv")

print()
print("The inferential analysis is now organized")
print("for final statistical reporting.")

print("=" * 70)