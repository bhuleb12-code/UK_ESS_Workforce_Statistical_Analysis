import os
import pandas as pd

# ================================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# FINAL REPORT INDEX
# ================================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("FINAL REPORT INDEX")
print("=" * 70)

# ----------------------------------------------------------------
# PATHS
# ----------------------------------------------------------------

BASE_DIR = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "03_Data_Processed"
)

REPORT_DIR = os.path.join(
    PROCESSED_DIR,
    "Final_Statistical_Report"
)

VISUAL_DIR = os.path.join(
    PROCESSED_DIR,
    "Regression_Visuals"
)

os.makedirs(REPORT_DIR, exist_ok=True)

# ----------------------------------------------------------------
# FILES TO INCLUDE
# ----------------------------------------------------------------

report_files = [
    {
        "Section": "Final Regression Analysis",
        "File": "01_final_regression_table.csv",
        "Description": "Final Model 4 regression coefficients, HC3 robust standard errors, p-values and confidence intervals"
    },
    {
        "Section": "Model Comparison",
        "File": "02_model_comparison.csv",
        "Description": "Comparison of Models 1 to 4 using R-squared and adjusted R-squared"
    },
    {
        "Section": "Regression Diagnostics",
        "File": "03_regression_diagnostics.csv",
        "Description": "Residual normality, heteroskedasticity, multicollinearity and influential observation diagnostics"
    },
    {
        "Section": "Regression Interpretation",
        "File": "04_regression_interpretation.csv",
        "Description": "Interpretation and statistical classification of the final model predictors"
    },
    {
        "Section": "Final Model Summary",
        "File": "05_final_model_summary.csv",
        "Description": "Core characteristics of the final regression model"
    },
    {
        "Section": "Significant Predictors",
        "File": "06_significant_predictors.csv",
        "Description": "Predictors statistically significant at the 5% level or stronger"
    },
    {
        "Section": "Non-Significant Predictors",
        "File": "07_non_significant_predictors.csv",
        "Description": "Predictors without statistically significant evidence of association"
    },
    {
        "Section": "Marginal Predictors",
        "File": "08_marginally_significant_predictors.csv",
        "Description": "Predictors showing marginal statistical evidence at the 10% level"
    },
    {
        "Section": "Executive Findings",
        "File": "09_executive_findings.csv",
        "Description": "Executive-level interpretation of the statistical findings"
    }
]

# ----------------------------------------------------------------
# BUILD REPORT INDEX
# ----------------------------------------------------------------

print()
print("Checking final analytical outputs...")
print()

index_rows = []

for item in report_files:

    file_path = os.path.join(
        REPORT_DIR,
        item["File"]
    )

    exists = os.path.exists(file_path)

    if exists:
        try:
            df = pd.read_csv(file_path)
            rows = len(df)
            columns = len(df.columns)
        except Exception:
            rows = "N/A"
            columns = "N/A"
    else:
        rows = 0
        columns = 0

    status = "AVAILABLE" if exists else "MISSING"

    index_rows.append({
        "Section": item["Section"],
        "File": item["File"],
        "Description": item["Description"],
        "Status": status,
        "Rows": rows,
        "Columns": columns
    })

# ----------------------------------------------------------------
# DISPLAY REPORT STATUS
# ----------------------------------------------------------------

index_df = pd.DataFrame(index_rows)

print("-" * 70)
print("FINAL REPORT COMPONENTS")
print("-" * 70)

print(
    index_df[
        [
            "Section",
            "File",
            "Status",
            "Rows",
            "Columns"
        ]
    ].to_string(index=False)
)

# ----------------------------------------------------------------
# CHECK VISUAL OUTPUTS
# ----------------------------------------------------------------

print()
print("-" * 70)
print("REGRESSION VISUALS")
print("-" * 70)

visual_files = [
    "model4_coefficient_plot.png",
    "model_r_squared_comparison.png"
]

visual_rows = []

for file_name in visual_files:

    file_path = os.path.join(
        VISUAL_DIR,
        file_name
    )

    exists = os.path.exists(file_path)

    visual_rows.append({
        "Visual": file_name,
        "Status": "AVAILABLE" if exists else "MISSING"
    })

    print(
        f"{file_name:<40} : "
        f"{'AVAILABLE' if exists else 'MISSING'}"
    )

# ----------------------------------------------------------------
# SAVE REPORT INDEX
# ----------------------------------------------------------------

index_path = os.path.join(
    REPORT_DIR,
    "10_final_report_index.csv"
)

index_df.to_csv(
    index_path,
    index=False
)

print()
print("-" * 70)
print("FINAL REPORT INDEX SAVED")
print("-" * 70)

print()
print("Output file:")
print(index_path)

# ----------------------------------------------------------------
# FINAL COMPLETENESS CHECK
# ----------------------------------------------------------------

available_reports = (
    index_df["Status"] == "AVAILABLE"
).sum()

total_reports = len(index_df)

available_visuals = sum(
    1
    for row in visual_rows
    if row["Status"] == "AVAILABLE"
)

total_visuals = len(visual_rows)

print()
print("-" * 70)
print("FINAL PROJECT OUTPUT CHECK")
print("-" * 70)

print(
    f"Report datasets available : "
    f"{available_reports}/{total_reports}"
)

print(
    f"Visual outputs available  : "
    f"{available_visuals}/{total_visuals}"
)

if (
    available_reports == total_reports
    and available_visuals == total_visuals
):
    print()
    print("RESULT : PASS")
    print("All final statistical report components are available.")

else:
    print()
    print("RESULT : CHECK REQUIRED")
    print("One or more final report components are missing.")

print()
print("=" * 70)
print("FINAL REPORT INDEX COMPLETE")
print("=" * 70)