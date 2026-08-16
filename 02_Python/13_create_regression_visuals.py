import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("REGRESSION VISUALISATION")
print("=" * 70)

# ----------------------------------------------------------------------
# FILE PATHS
# ----------------------------------------------------------------------

BASE_PATH = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"

INPUT_FILE = os.path.join(
    BASE_PATH,
    "03_Data_Processed",
    "uk_workforce_final_regression_table.csv"
)

OUTPUT_DIR = os.path.join(
    BASE_PATH,
    "03_Data_Processed",
    "Regression_Visuals"
)

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ----------------------------------------------------------------------
# READ FINAL REGRESSION RESULTS
# ----------------------------------------------------------------------

print("\nReading final regression results...")

df = pd.read_csv(INPUT_FILE)

print("Predictors loaded :", len(df))

# ----------------------------------------------------------------------
# PREPARE DATA
# ----------------------------------------------------------------------

# Remove intercept if it exists
df = df[
    ~df["Predictor"].str.lower().isin(
        ["const", "constant", "intercept"]
    )
].copy()

# Convert numerical columns
df["Coefficient (β)"] = pd.to_numeric(
    df["Coefficient (β)"],
    errors="coerce"
)

df["Robust SE"] = pd.to_numeric(
    df["Robust SE"],
    errors="coerce"
)

# Calculate 95% confidence intervals
df["CI Lower"] = (
    df["Coefficient (β)"] -
    1.96 * df["Robust SE"]
)

df["CI Upper"] = (
    df["Coefficient (β)"] +
    1.96 * df["Robust SE"]
)

# Sort by coefficient
df = df.sort_values(
    "Coefficient (β)"
).reset_index(drop=True)

# ----------------------------------------------------------------------
# COEFFICIENT PLOT
# ----------------------------------------------------------------------

print("\nCreating coefficient plot...")

fig, ax = plt.subplots(
    figsize=(11, 7)
)

y_positions = np.arange(len(df))

coefficients = df["Coefficient (β)"].values
lower_errors = (
    coefficients -
    df["CI Lower"].values
)
upper_errors = (
    df["CI Upper"].values -
    coefficients
)

# Plot coefficients with 95% confidence intervals
ax.errorbar(
    coefficients,
    y_positions,
    xerr=[
        lower_errors,
        upper_errors
    ],
    fmt="o",
    capsize=5,
    markersize=7
)

# Zero reference line
ax.axvline(
    0,
    linestyle="--",
    linewidth=1
)

# Predictor labels
ax.set_yticks(y_positions)
ax.set_yticklabels(
    df["Predictor"]
)

# Labels
ax.set_xlabel(
    "Regression coefficient (β)"
)

ax.set_ylabel(
    "Predictor"
)

ax.set_title(
    "Model 4: Predictors of Satisfaction with Life"
)

# Grid
ax.grid(
    axis="x",
    linestyle=":",
    alpha=0.5
)

plt.tight_layout()

coefficient_file = os.path.join(
    OUTPUT_DIR,
    "model4_coefficient_plot.png"
)

plt.savefig(
    coefficient_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(
    "Coefficient plot saved:"
)
print(coefficient_file)

# ----------------------------------------------------------------------
# MODEL R-SQUARED COMPARISON
# ----------------------------------------------------------------------

print("\nCreating model R-squared comparison...")

model_file = os.path.join(
    BASE_PATH,
    "03_Data_Processed",
    "uk_workforce_model_comparison.csv"
)

models = pd.read_csv(model_file)

# Convert R-squared
models["R_squared"] = pd.to_numeric(
    models["R_squared"],
    errors="coerce"
)

# Convert to percentage
models["R_squared_percent"] = (
    models["R_squared"] * 100
)

fig, ax = plt.subplots(
    figsize=(10, 6)
)

x_positions = np.arange(
    len(models)
)

ax.bar(
    x_positions,
    models["R_squared_percent"]
)

ax.set_xticks(
    x_positions
)

ax.set_xticklabels(
    [
        "Model 1\nDemographic",
        "Model 2\nEconomic/Work",
        "Model 3\nInstitutional",
        "Model 4\nFull Core"
    ]
)

ax.set_ylabel(
    "R-squared (%)"
)

ax.set_title(
    "Explanatory Power of Regression Models"
)

ax.grid(
    axis="y",
    linestyle=":",
    alpha=0.5
)

# Add values above bars
for i, value in enumerate(
    models["R_squared_percent"]
):
    ax.text(
        i,
        value + 0.5,
        f"{value:.1f}%",
        ha="center"
    )

plt.tight_layout()

model_file_output = os.path.join(
    OUTPUT_DIR,
    "model_r_squared_comparison.png"
)

plt.savefig(
    model_file_output,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print(
    "Model comparison chart saved:"
)

print(model_file_output)

# ----------------------------------------------------------------------
# SUMMARY
# ----------------------------------------------------------------------

print("\n" + "=" * 70)
print("REGRESSION VISUALISATION COMPLETE")
print("=" * 70)

print("\nVisual outputs created:")

print(
    "1. Model 4 coefficient plot"
)

print(
    "2. Model R-squared comparison"
)

print("\nOutput directory:")
print(OUTPUT_DIR)

print("\n" + "=" * 70)