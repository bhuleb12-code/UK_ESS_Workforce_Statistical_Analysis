import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.outliers_influence import variance_inflation_factor

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("REGRESSION DIAGNOSTICS")
print("=" * 70)

# ==============================================================
# 1. LOAD DATA
# ==============================================================

file_path = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_statistical_dataset.csv"
)

df = pd.read_csv(file_path)

print("\nReading statistical dataset...")
print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df.columns):,}")

# ==============================================================
# 2. MODEL 4
# ==============================================================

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

model_data = df[[outcome] + predictors].dropna()

X = model_data[predictors]
y = model_data[outcome]

X = sm.add_constant(X)

model = sm.OLS(y, X).fit()

residuals = model.resid
fitted = model.fittedvalues

print("\n" + "-" * 70)
print("MODEL 4 DIAGNOSTIC BASE")
print("-" * 70)

print(f"Outcome variable : {outcome}")
print(f"Predictors       : {len(predictors)}")
print(f"Complete cases   : {len(model_data):,}")
print(f"R-squared        : {model.rsquared:.4f}")
print(f"Adjusted R²      : {model.rsquared_adj:.4f}")

# ==============================================================
# 3. RESIDUAL SUMMARY
# ==============================================================

print("\n" + "-" * 70)
print("1. RESIDUAL SUMMARY")
print("-" * 70)

print(f"Mean residual     : {residuals.mean():.6f}")
print(f"Std residual      : {residuals.std():.6f}")
print(f"Minimum residual  : {residuals.min():.6f}")
print(f"Maximum residual  : {residuals.max():.6f}")

# ==============================================================
# 4. NORMALITY
# ==============================================================

print("\n" + "-" * 70)
print("2. RESIDUAL NORMALITY")
print("-" * 70)

jb = stats.jarque_bera(residuals)

jb_stat = jb.statistic
jb_pvalue = jb.pvalue

skewness = stats.skew(residuals)
kurtosis = stats.kurtosis(residuals, fisher=False)

print(f"Jarque-Bera statistic : {jb_stat:.4f}")
print(f"Jarque-Bera p-value   : {jb_pvalue:.6f}")
print(f"Skewness              : {skewness:.4f}")
print(f"Kurtosis              : {kurtosis:.4f}")

if jb_pvalue < 0.05:
    print("Result                : Residuals deviate from normality")
else:
    print("Result                : No significant evidence against normality")

# ==============================================================
# 5. HETEROSKEDASTICITY
# ==============================================================

print("\n" + "-" * 70)
print("3. HETEROSKEDASTICITY")
print("-" * 70)

bp = het_breuschpagan(residuals, X)

bp_lm = bp[0]
bp_lm_p = bp[1]
bp_f = bp[2]
bp_f_p = bp[3]

print(f"Breusch-Pagan LM statistic : {bp_lm:.4f}")
print(f"LM p-value                : {bp_lm_p:.6f}")
print(f"F statistic               : {bp_f:.4f}")
print(f"F p-value                 : {bp_f_p:.6f}")

if bp_lm_p < 0.05:
    print("Result                    : Evidence of heteroskedasticity")
else:
    print("Result                    : No significant evidence of heteroskedasticity")

# ==============================================================
# 6. MULTICOLLINEARITY
# ==============================================================

print("\n" + "-" * 70)
print("4. MULTICOLLINEARITY")
print("-" * 70)

vif_results = []

for i, variable in enumerate(X.columns):

    if variable == "const":
        continue

    vif = variance_inflation_factor(X.values, i)

    vif_results.append({
        "Variable": variable,
        "VIF": vif
    })

vif_df = pd.DataFrame(vif_results)

print(vif_df.to_string(index=False))

max_vif = vif_df["VIF"].max()

print("\nVIF interpretation:")
print("VIF < 5    : Generally acceptable")
print("VIF 5–10   : Potential multicollinearity")
print("VIF > 10   : Serious multicollinearity")

# ==============================================================
# 7. INFLUENTIAL OBSERVATIONS
# ==============================================================

print("\n" + "-" * 70)
print("5. INFLUENTIAL OBSERVATIONS")
print("-" * 70)

influence = model.get_influence()

cooks_distance = influence.cooks_distance[0]

max_cooks = np.max(cooks_distance)

cook_threshold = 4 / len(model_data)

influential_count = np.sum(
    cooks_distance > cook_threshold
)

print(f"Maximum Cook's distance : {max_cooks:.6f}")
print(f"Mean Cook's distance    : {np.mean(cooks_distance):.6f}")
print(f"Screening threshold     : {cook_threshold:.6f}")
print(f"Above threshold         : {influential_count:,}")

if influential_count > 0:
    print("Result                  : Potential influential observations detected")
else:
    print("Result                  : No observations exceed the screening threshold")

# ==============================================================
# 8. STANDARDIZED RESIDUALS
# ==============================================================

print("\n" + "-" * 70)
print("6. STANDARDIZED RESIDUALS")
print("-" * 70)

standardized_residuals = influence.resid_studentized_internal

extreme_count = np.sum(
    np.abs(standardized_residuals) > 3
)

print(
    f"Minimum standardized residual : "
    f"{standardized_residuals.min():.4f}"
)

print(
    f"Maximum standardized residual : "
    f"{standardized_residuals.max():.4f}"
)

print(
    f"Observations with |standardized residual| > 3 : "
    f"{extreme_count:,}"
)

# ==============================================================
# 9. FINAL SUMMARY
# ==============================================================

print("\n" + "=" * 70)
print("DIAGNOSTIC SUMMARY")
print("=" * 70)

print(f"Sample size                 : {len(model_data):,}")
print(f"R-squared                   : {model.rsquared:.4f}")
print(f"Adjusted R-squared          : {model.rsquared_adj:.4f}")

print("\nNormality")
print(f"Jarque-Bera p-value         : {jb_pvalue:.6f}")

print("\nHeteroskedasticity")
print(f"Breusch-Pagan p-value       : {bp_lm_p:.6f}")

print("\nMulticollinearity")
print(f"Maximum predictor VIF       : {max_vif:.4f}")

print("\nInfluential observations")
print(f"Cook's D threshold          : {cook_threshold:.6f}")
print(f"Above threshold             : {influential_count:,}")

print("\nExtreme residuals")
print(f"|Standardized residual| > 3 : {extreme_count:,}")

# ==============================================================
# 10. SAVE RESULTS
# ==============================================================

diagnostic_summary = pd.DataFrame({
    "Diagnostic": [
        "Sample_Size",
        "R_squared",
        "Adjusted_R_squared",
        "Jarque_Bera_Statistic",
        "Jarque_Bera_p_value",
        "Skewness",
        "Kurtosis",
        "Breusch_Pagan_LM",
        "Breusch_Pagan_p_value",
        "Maximum_VIF",
        "Maximum_Cooks_Distance",
        "Cooks_Distance_Threshold",
        "Influential_Observations",
        "Extreme_Standardized_Residuals"
    ],

    "Value": [
        len(model_data),
        model.rsquared,
        model.rsquared_adj,
        jb_stat,
        jb_pvalue,
        skewness,
        kurtosis,
        bp_lm,
        bp_lm_p,
        max_vif,
        max_cooks,
        cook_threshold,
        influential_count,
        extreme_count
    ]
})

output_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_regression_diagnostics.csv"
)

diagnostic_summary.to_csv(output_file, index=False)

print("\nDiagnostic results saved to:")
print(output_file)

print("\n" + "=" * 70)
print("REGRESSION DIAGNOSTICS COMPLETE")
print("=" * 70)