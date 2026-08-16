import pandas as pd
import numpy as np
import statsmodels.api as sm

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("ROBUST REGRESSION ANALYSIS")
print("=" * 70)

# ----------------------------------------------------------------------
# 1. FILE PATH
# ----------------------------------------------------------------------

input_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_statistical_dataset.csv"
)

output_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_robust_regression_results.csv"
)

# ----------------------------------------------------------------------
# 2. READ DATA
# ----------------------------------------------------------------------

print("\nReading statistical dataset...")

df = pd.read_csv(input_file)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df.columns):,}")

# ----------------------------------------------------------------------
# 3. MODEL 4 SPECIFICATION
# ----------------------------------------------------------------------

outcome = "stflife"

predictors = [
    "agea",
    "female",
    "eduyrs",
    "hinctnta",
    "employed",
    "work_hours",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu"
]

print("\n" + "-" * 70)
print("MODEL 4 - FULL CORE MODEL")
print("-" * 70)

print(f"Outcome variable : {outcome}")
print(f"Predictors       : {len(predictors)}")

# ----------------------------------------------------------------------
# 4. COMPLETE CASE DATA
# ----------------------------------------------------------------------

model_df = df[[outcome] + predictors].dropna().copy()

print(f"Complete cases   : {len(model_df):,}")

# ----------------------------------------------------------------------
# 5. CREATE X AND Y
# ----------------------------------------------------------------------

y = model_df[outcome]

X = model_df[predictors]

X = sm.add_constant(X)

# ----------------------------------------------------------------------
# 6. ORDINARY OLS MODEL
# ----------------------------------------------------------------------

print("\n" + "-" * 70)
print("ORDINARY OLS RESULTS")
print("-" * 70)

ols_model = sm.OLS(y, X).fit()

print(ols_model.summary())

# ----------------------------------------------------------------------
# 7. HC3 ROBUST MODEL
# ----------------------------------------------------------------------

print("\n" + "-" * 70)
print("HC3 ROBUST STANDARD ERRORS")
print("-" * 70)

robust_model = ols_model.get_robustcov_results(cov_type="HC3")

print(robust_model.summary())

# ----------------------------------------------------------------------
# 8. EXTRACT ROBUST RESULTS
# ----------------------------------------------------------------------

variable_names = X.columns.tolist()

results = pd.DataFrame({
    "Variable": variable_names,
    "Coefficient": robust_model.params,
    "Robust_Std_Error": robust_model.bse,
    "Robust_t": robust_model.tvalues,
    "Robust_p_value": robust_model.pvalues,
    "CI_Lower_95": robust_model.conf_int()[:, 0],
    "CI_Upper_95": robust_model.conf_int()[:, 1]
})

# ----------------------------------------------------------------------
# 9. SIGNIFICANCE INTERPRETATION
# ----------------------------------------------------------------------

def significance_label(p):

    if p < 0.001:
        return "*** Highly significant (p < 0.001)"

    elif p < 0.01:
        return "** Significant (p < 0.01)"

    elif p < 0.05:
        return "* Significant (p < 0.05)"

    elif p < 0.10:
        return "† Marginal significance (p < 0.10)"

    else:
        return "Not statistically significant"


results["Significance"] = results["Robust_p_value"].apply(
    significance_label
)

# ----------------------------------------------------------------------
# 10. MODEL STATISTICS
# ----------------------------------------------------------------------

model_statistics = pd.DataFrame({
    "Statistic": [
        "Sample size",
        "R_squared",
        "Adjusted_R_squared",
        "Number_of_predictors",
        "Covariance_type"
    ],

    "Value": [
        len(model_df),
        robust_model.rsquared,
        robust_model.rsquared_adj,
        len(predictors),
        "HC3 heteroskedasticity-robust"
    ]
})

# ----------------------------------------------------------------------
# 11. DISPLAY KEY RESULTS
# ----------------------------------------------------------------------

print("\n" + "-" * 70)
print("ROBUST REGRESSION COEFFICIENTS")
print("-" * 70)

display_columns = [
    "Variable",
    "Coefficient",
    "Robust_Std_Error",
    "Robust_t",
    "Robust_p_value",
    "Significance"
]

print(
    results[display_columns].to_string(
        index=False,
        float_format=lambda x: f"{x:.4f}"
    )
)

# ----------------------------------------------------------------------
# 12. MODEL SUMMARY
# ----------------------------------------------------------------------

print("\n" + "-" * 70)
print("ROBUST MODEL SUMMARY")
print("-" * 70)

print(f"Sample size          : {len(model_df):,}")
print(f"R-squared            : {robust_model.rsquared:.4f}")
print(f"Adjusted R-squared   : {robust_model.rsquared_adj:.4f}")
print(f"Covariance estimator : HC3 robust")

# ----------------------------------------------------------------------
# 13. EXPORT
# ----------------------------------------------------------------------

results.to_csv(output_file, index=False)

print("\n" + "=" * 70)
print("ROBUST REGRESSION ANALYSIS COMPLETE")
print("=" * 70)

print("\nResults saved to:")
print(output_file)

print("\nThe final Model 4 coefficients can now be interpreted")
print("using heteroskedasticity-robust standard errors.")