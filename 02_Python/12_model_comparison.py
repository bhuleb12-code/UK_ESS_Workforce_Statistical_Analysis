import pandas as pd

# ==============================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# MODEL COMPARISON
# ==============================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("MODEL COMPARISON")
print("=" * 70)

# --------------------------------------------------------------
# MODEL RESULTS
# --------------------------------------------------------------

models = [
    {
        "Model": "Model 1 - Demographic",
        "N": 1536,
        "R_squared": 0.013750,
        "Adjusted_R_squared": 0.011819
    },
    {
        "Model": "Model 2 - Economic and Work",
        "N": 1097,
        "R_squared": 0.065886,
        "Adjusted_R_squared": 0.060744
    },
    {
        "Model": "Model 3 - Institutional Satisfaction",
        "N": 1479,
        "R_squared": 0.133847,
        "Adjusted_R_squared": 0.131497
    },
    {
        "Model": "Model 4 - Full Core Model",
        "N": 987,
        "R_squared": 0.185886,
        "Adjusted_R_squared": 0.177545
    }
]

df = pd.DataFrame(models)

# --------------------------------------------------------------
# CALCULATE CHANGE IN R-SQUARED
# --------------------------------------------------------------

df["R_squared_change"] = df["R_squared"].diff()

df["Adjusted_R_squared_change"] = (
    df["Adjusted_R_squared"].diff()
)

# First model has no previous model
df.loc[0, "R_squared_change"] = None
df.loc[0, "Adjusted_R_squared_change"] = None

# --------------------------------------------------------------
# DISPLAY MODEL COMPARISON
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("MODEL COMPARISON")
print("-" * 70)

print(
    df[
        [
            "Model",
            "N",
            "R_squared",
            "Adjusted_R_squared",
            "R_squared_change",
            "Adjusted_R_squared_change"
        ]
    ].to_string(index=False)
)

# --------------------------------------------------------------
# INTERPRETATION
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("MODEL INTERPRETATION")
print("-" * 70)

for i in range(len(df)):

    model = df.loc[i, "Model"]
    r2 = df.loc[i, "R_squared"]
    adj_r2 = df.loc[i, "Adjusted_R_squared"]
    n = df.loc[i, "N"]

    print(f"\n{model}")
    print(f"Sample size       : {n}")
    print(f"R-squared         : {r2:.4f}")
    print(f"Adjusted R-squared: {adj_r2:.4f}")

    if i > 0:

        change = df.loc[i, "R_squared_change"]

        print(
            f"Change in R²      : "
            f"{change:.4f} "
            f"({change * 100:.2f} percentage points)"
        )

# --------------------------------------------------------------
# BEST FIT
# --------------------------------------------------------------

best_model = df.loc[
    df["R_squared"].idxmax()
]

print("\n" + "-" * 70)
print("MODEL WITH HIGHEST R-SQUARED")
print("-" * 70)

print(f"Model       : {best_model['Model']}")
print(f"R-squared   : {best_model['R_squared']:.4f}")
print(
    f"Adjusted R² : "
    f"{best_model['Adjusted_R_squared']:.4f}"
)

# --------------------------------------------------------------
# OVERALL INTERPRETATION
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("OVERALL INTERPRETATION")
print("-" * 70)

print(
    "\nThe explanatory power of the models increases as additional "
    "predictor domains are considered."
)

print(
    "\nThe demographic model explains approximately "
    "1.4% of the variation in life satisfaction."
)

print(
    "\nThe economic and work model explains approximately "
    "6.6% of the variation."
)

print(
    "\nThe institutional satisfaction model explains approximately "
    "13.4% of the variation."
)

print(
    "\nThe full core model explains approximately "
    "18.6% of the variation."
)

print(
    "\nThe institutional satisfaction domain produces a particularly "
    "substantial increase in explanatory power relative to the "
    "economic/work model."
)

print(
    "\nIMPORTANT MODEL-COMPARISON CAVEAT:"
)

print(
    "The models do not use identical sample sizes because missing "
    "data cause different numbers of complete cases."
)

print(
    "Therefore, differences in R-squared should be interpreted "
    "descriptively rather than as definitive evidence that one "
    "predictor block contributes more than another."
)

# --------------------------------------------------------------
# SAVE RESULTS
# --------------------------------------------------------------

output_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_model_comparison.csv"
)

df.to_csv(output_file, index=False)

# --------------------------------------------------------------
# COMPLETE
# --------------------------------------------------------------

print("\n" + "=" * 70)
print("MODEL COMPARISON COMPLETE")
print("=" * 70)

print("\nOutput file:")
print(output_file)