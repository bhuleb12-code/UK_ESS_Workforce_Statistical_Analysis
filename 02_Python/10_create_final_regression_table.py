import pandas as pd

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("CREATING FINAL REGRESSION TABLE")
print("=" * 70)

input_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_robust_regression_results.csv"
)

output_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_final_regression_table.csv"
)

print("\nReading robust regression results...")

df = pd.read_csv(input_file)

# ------------------------------------------------------------
# Remove intercept
# ------------------------------------------------------------

df = df[df["Variable"] != "const"].copy()

# ------------------------------------------------------------
# Rename variables for presentation
# ------------------------------------------------------------

variable_labels = {
    "agea": "Age",
    "female": "Female",
    "eduyrs": "Years of education",
    "hinctnta": "Household income decile",
    "employed": "Employed",
    "work_hours": "Weekly work hours",
    "stfeco": "Satisfaction with economy",
    "stfgov": "Satisfaction with government",
    "stfdem": "Satisfaction with democracy",
    "stfedu": "Satisfaction with education"
}

df["Predictor"] = df["Variable"].map(variable_labels)

# ------------------------------------------------------------
# Format p-values
# ------------------------------------------------------------

def format_p(p):

    if p < 0.001:
        return "<0.001"
    else:
        return f"{p:.3f}"

df["p_value"] = df["Robust_p_value"].apply(format_p)

# ------------------------------------------------------------
# Format confidence interval
# ------------------------------------------------------------

df["95% CI"] = (
    df["CI_Lower_95"].round(3).astype(str)
    + " to "
    + df["CI_Upper_95"].round(3).astype(str)
)

# ------------------------------------------------------------
# Create final table
# ------------------------------------------------------------

final_table = pd.DataFrame({
    "Predictor": df["Predictor"],
    "Coefficient (β)": df["Coefficient"].round(4),
    "Robust SE": df["Robust_Std_Error"].round(4),
    "t": df["Robust_t"].round(3),
    "p-value": df["p_value"],
    "95% CI": df["95% CI"],
    "Significance": df["Significance"]
})

# ------------------------------------------------------------
# Display
# ------------------------------------------------------------

print("\n" + "-" * 70)
print("FINAL ROBUST REGRESSION TABLE")
print("-" * 70)

print(final_table.to_string(index=False))

# ------------------------------------------------------------
# Model information
# ------------------------------------------------------------

print("\n" + "-" * 70)
print("MODEL INFORMATION")
print("-" * 70)

print("Outcome variable : Satisfaction with life as a whole")
print("Model            : Full Core Model")
print("Sample size      : 987")
print("R-squared        : 0.1859")
print("Adjusted R²      : 0.1775")
print("Standard errors  : HC3 heteroskedasticity-robust")

# ------------------------------------------------------------
# Export
# ------------------------------------------------------------

final_table.to_csv(output_file, index=False)

print("\n" + "=" * 70)
print("FINAL REGRESSION TABLE CREATED")
print("=" * 70)

print("\nOutput file:")
print(output_file)