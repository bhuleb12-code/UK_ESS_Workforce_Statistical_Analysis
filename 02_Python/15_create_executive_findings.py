import pandas as pd
import os

# ======================================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# CREATING EXECUTIVE FINDINGS
# ======================================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("CREATING EXECUTIVE FINDINGS")
print("=" * 70)

# ----------------------------------------------------------------------
# PATHS
# ----------------------------------------------------------------------

BASE_DIR = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"

REPORT_DIR = os.path.join(
    BASE_DIR,
    "03_Data_Processed",
    "Final_Statistical_Report"
)

OUTPUT_FILE = os.path.join(
    REPORT_DIR,
    "09_executive_findings.csv"
)

REGRESSION_FILE = os.path.join(
    REPORT_DIR,
    "01_final_regression_table.csv"
)

MODEL_FILE = os.path.join(
    REPORT_DIR,
    "02_model_comparison.csv"
)

SUMMARY_FILE = os.path.join(
    REPORT_DIR,
    "05_final_model_summary.csv"
)

# ----------------------------------------------------------------------
# CHECK FILES
# ----------------------------------------------------------------------

required_files = [
    REGRESSION_FILE,
    MODEL_FILE,
    SUMMARY_FILE
]

for file_path in required_files:
    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Required file not found:\n{file_path}"
        )

# ----------------------------------------------------------------------
# READ FINAL ANALYTICAL OUTPUTS
# ----------------------------------------------------------------------

print()
print("Reading final analytical outputs...")

regression = pd.read_csv(REGRESSION_FILE)
models = pd.read_csv(MODEL_FILE)
summary = pd.read_csv(SUMMARY_FILE)

print(f"Regression predictors loaded : {len(regression)}")
print(f"Models loaded                : {len(models)}")

# ----------------------------------------------------------------------
# HELPER FUNCTIONS
# ----------------------------------------------------------------------

def get_value(df, column, search_value):
    """
    Return the value from a dataframe row where column equals search_value.
    """
    row = df[df[column].astype(str).str.strip() == str(search_value).strip()]

    if row.empty:
        return None

    return row.iloc[0]


def get_regression_row(predictor):
    """
    Locate a predictor in the final regression table.
    """
    matches = regression[
        regression["Predictor"]
        .astype(str)
        .str.strip()
        .str.lower()
        == predictor.strip().lower()
    ]

    if matches.empty:
        raise ValueError(
            f"Predictor not found in regression table: {predictor}"
        )

    return matches.iloc[0]


def format_p_value(value):
    """
    Format p-values for executive reporting.
    """
    value = str(value).strip()

    if value.startswith("<"):
        return value

    try:
        numeric = float(value)

        if numeric < 0.001:
            return "<0.001"
        elif numeric < 0.01:
            return f"{numeric:.3f}"
        elif numeric < 0.1:
            return f"{numeric:.3f}"
        else:
            return f"{numeric:.3f}"

    except ValueError:
        return value


# ----------------------------------------------------------------------
# MODEL INFORMATION
# ----------------------------------------------------------------------

full_model = models[
    models["Model"]
    .astype(str)
    .str.contains("Full Core Model", case=False, na=False)
]

if full_model.empty:
    raise ValueError("Full Core Model was not found in model comparison.")

full_model = full_model.iloc[0]

sample_size = int(full_model["N"])
r_squared = float(full_model["R_squared"])
adjusted_r_squared = float(full_model["Adjusted_R_squared"])

# ----------------------------------------------------------------------
# REGRESSION PREDICTORS
# ----------------------------------------------------------------------

age = get_regression_row("Age")
income = get_regression_row("Household income decile")
economy = get_regression_row("Satisfaction with economy")
education = get_regression_row("Satisfaction with education")

female = get_regression_row("Female")
government = get_regression_row("Satisfaction with government")

education_years = get_regression_row("Years of education")
employed = get_regression_row("Employed")
work_hours = get_regression_row("Weekly work hours")
democracy = get_regression_row("Satisfaction with democracy")

# ----------------------------------------------------------------------
# EXTRACT VALUES
# ----------------------------------------------------------------------

age_beta = float(age["Coefficient (β)"])
age_p = format_p_value(age["p-value"])

income_beta = float(income["Coefficient (β)"])
income_p = format_p_value(income["p-value"])

economy_beta = float(economy["Coefficient (β)"])
economy_p = format_p_value(economy["p-value"])

education_beta = float(education["Coefficient (β)"])
education_p = format_p_value(education["p-value"])

female_beta = float(female["Coefficient (β)"])
female_p = format_p_value(female["p-value"])

government_beta = float(government["Coefficient (β)"])
government_p = format_p_value(government["p-value"])

# ----------------------------------------------------------------------
# EXECUTIVE FINDINGS
# ----------------------------------------------------------------------

findings = []

# ----------------------------------------------------------------------
# FINDING 1
# ----------------------------------------------------------------------

finding_1 = (
    f"The Full Core Model explains approximately "
    f"{r_squared * 100:.1f}% of the variation in satisfaction with life "
    f"among {sample_size:,} complete cases. The adjusted R-squared is "
    f"{adjusted_r_squared * 100:.1f}%, indicating that the model retains "
    f"substantial explanatory information after accounting for the number "
    f"of predictors."
)

findings.append({
    "Finding_Number": 1,
    "Category": "Overall Model",
    "Finding": finding_1
})

print()
print("-" * 70)
print("1. EXECUTIVE FINDINGS")
print("-" * 70)

print()
print("Finding 1:")
print(finding_1)

# ----------------------------------------------------------------------
# FINDING 2
# ----------------------------------------------------------------------

finding_2 = (
    f"Satisfaction with the economy has the largest statistically "
    f"significant coefficient in the final model "
    f"(β = {economy_beta:.4f}, p = {economy_p}). "
    f"This indicates a positive association with satisfaction with life, "
    f"holding the other predictors in the model constant."
)

findings.append({
    "Finding_Number": 2,
    "Category": "Strongest Predictor",
    "Finding": finding_2
})

print()
print("Finding 2:")
print(finding_2)

# ----------------------------------------------------------------------
# FINDING 3
# ----------------------------------------------------------------------

finding_3 = (
    f"Household income decile is positively associated with life "
    f"satisfaction (β = {income_beta:.4f}, p = {income_p}). "
    f"Higher household income deciles are therefore associated with "
    f"higher reported life satisfaction after controlling for the other "
    f"variables in the model."
)

findings.append({
    "Finding_Number": 3,
    "Category": "Economic Factor",
    "Finding": finding_3
})

print()
print("Finding 3:")
print(finding_3)

# ----------------------------------------------------------------------
# FINDING 4
# ----------------------------------------------------------------------

finding_4 = (
    f"Satisfaction with education is positively associated with life "
    f"satisfaction (β = {education_beta:.4f}, p = {education_p}). "
    f"This indicates that respondents who report greater satisfaction "
    f"with education also tend to report higher overall life satisfaction, "
    f"controlling for the other predictors."
)

findings.append({
    "Finding_Number": 4,
    "Category": "Education",
    "Finding": finding_4
})

print()
print("Finding 4:")
print(finding_4)

# ----------------------------------------------------------------------
# FINDING 5
# ----------------------------------------------------------------------

finding_5 = (
    f"Age is positively associated with life satisfaction "
    f"(β = {age_beta:.4f}, p = {age_p}). "
    f"Within this model, higher age is associated with higher reported "
    f"satisfaction with life, holding the other predictors constant."
)

findings.append({
    "Finding_Number": 5,
    "Category": "Demographic Factor",
    "Finding": finding_5
})

print()
print("Finding 5:")
print(finding_5)

# ----------------------------------------------------------------------
# FINDING 6
# ----------------------------------------------------------------------

finding_6 = (
    f"Satisfaction with government shows marginal statistical evidence "
    f"of a positive association with life satisfaction "
    f"(β = {government_beta:.4f}, p = {government_p}). "
    f"However, this evidence does not meet the conventional 5% "
    f"statistical significance threshold."
)

findings.append({
    "Finding_Number": 6,
    "Category": "Institutional Factor",
    "Finding": finding_6
})

print()
print("Finding 6:")
print(finding_6)

# ----------------------------------------------------------------------
# FINDING 7
# ----------------------------------------------------------------------

finding_7 = (
    f"Female respondents show marginal statistical evidence of higher "
    f"life satisfaction relative to the reference category "
    f"(β = {female_beta:.4f}, p = {female_p}). "
    f"Because the p-value is above 0.05, this should be interpreted "
    f"as marginal rather than statistically significant evidence."
)

findings.append({
    "Finding_Number": 7,
    "Category": "Gender",
    "Finding": finding_7
})

print()
print("Finding 7:")
print(finding_7)

# ----------------------------------------------------------------------
# FINDING 8
# ----------------------------------------------------------------------

finding_8 = (
    "Years of education, employment status, weekly work hours and "
    "satisfaction with democracy are not statistically significant "
    "predictors of life satisfaction in the Full Core Model. "
    "Their coefficients should therefore not be interpreted as evidence "
    "of a reliable independent association in this specification."
)

findings.append({
    "Finding_Number": 8,
    "Category": "Non-Significant Predictors",
    "Finding": finding_8
})

print()
print("Finding 8:")
print(finding_8)

# ----------------------------------------------------------------------
# FINDING 9
# ----------------------------------------------------------------------

finding_9 = (
    "The model comparison shows that explanatory power increases as "
    "additional predictor domains are incorporated. The demographic "
    "model explains approximately 1.4% of the variation, the economic "
    "and work model explains approximately 6.6%, the institutional "
    "satisfaction model explains approximately 13.4%, and the Full Core "
    "Model explains approximately 18.6%."
)

findings.append({
    "Finding_Number": 9,
    "Category": "Model Comparison",
    "Finding": finding_9
})

print()
print("Finding 9:")
print(finding_9)

# ----------------------------------------------------------------------
# FINDING 10
# ----------------------------------------------------------------------

finding_10 = (
    "The regression diagnostics identified heteroskedasticity and "
    "non-normality of residuals. Multicollinearity among the substantive "
    "predictors was not a concern, with the maximum predictor VIF "
    "approximately 2.48. HC3 heteroskedasticity-robust standard errors "
    "were therefore used for the final inferential interpretation."
)

findings.append({
    "Finding_Number": 10,
    "Category": "Statistical Robustness",
    "Finding": finding_10
})

print()
print("Finding 10:")
print(finding_10)

# ----------------------------------------------------------------------
# FINDING 11
# ----------------------------------------------------------------------

finding_11 = (
    "The final model should be interpreted as identifying statistical "
    "associations rather than causal effects. The results indicate which "
    "variables are associated with life satisfaction after controlling "
    "for the other variables included in the model, but they do not by "
    "themselves establish causality."
)

findings.append({
    "Finding_Number": 11,
    "Category": "Interpretation Caveat",
    "Finding": finding_11
})

print()
print("Finding 11:")
print(finding_11)

# ----------------------------------------------------------------------
# CREATE DATAFRAME
# ----------------------------------------------------------------------

findings_df = pd.DataFrame(findings)

# ----------------------------------------------------------------------
# SAVE OUTPUT
# ----------------------------------------------------------------------

os.makedirs(REPORT_DIR, exist_ok=True)

findings_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

# ----------------------------------------------------------------------
# SUMMARY
# ----------------------------------------------------------------------

print()
print("-" * 70)
print("EXECUTIVE FINDINGS SUMMARY")
print("-" * 70)

print()
print(f"Total executive findings : {len(findings_df)}")
print(f"Sample size              : {sample_size:,}")
print(f"R-squared                : {r_squared:.4f}")
print(f"Adjusted R-squared       : {adjusted_r_squared:.4f}")

print()
print("Statistically significant predictors:")
print("  1. Age")
print("  2. Household income decile")
print("  3. Satisfaction with economy")
print("  4. Satisfaction with education")

print()
print("Marginally significant predictors:")
print("  1. Female")
print("  2. Satisfaction with government")

print()
print("Non-statistically significant predictors:")
print("  1. Years of education")
print("  2. Employed")
print("  3. Weekly work hours")
print("  4. Satisfaction with democracy")

print()
print("-" * 70)
print("EXECUTIVE FINDINGS SAVED")
print("-" * 70)

print()
print("Output file:")
print(OUTPUT_FILE)

print()
print("=" * 70)