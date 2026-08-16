import pandas as pd
import os

# ==============================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# FINAL REGRESSION INTERPRETATION
# ==============================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("FINAL REGRESSION INTERPRETATION")
print("=" * 70)

# --------------------------------------------------------------
# FILE PATHS
# --------------------------------------------------------------

input_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_final_regression_table.csv"
)

output_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_regression_interpretation.csv"
)

# --------------------------------------------------------------
# READ FINAL REGRESSION TABLE
# --------------------------------------------------------------

print("\nReading final regression results...")

df = pd.read_csv(input_file)

print(f"Predictors loaded : {len(df)}")

# --------------------------------------------------------------
# DEFINE SIGNIFICANCE
# --------------------------------------------------------------

def classify_significance(p):

    if p < 0.001:
        return "Highly significant (p < 0.001)"
    elif p < 0.01:
        return "Significant (p < 0.01)"
    elif p < 0.05:
        return "Significant (p < 0.05)"
    elif p < 0.10:
        return "Marginal significance (p < 0.10)"
    else:
        return "Not statistically significant"


df["Significance_Category"] = df["p-value"].apply(
    lambda x: classify_significance(
        float(str(x).replace("<0.001", "0.0001"))
    )
)

# --------------------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("PREDICTOR INTERPRETATION")
print("-" * 70)

for _, row in df.iterrows():

    predictor = row["Predictor"]
    coefficient = row["Coefficient (β)"]
    p_value = str(row["p-value"])

    # Convert p-value for classification
    if "<0.001" in p_value:
        numeric_p = 0.0001
    else:
        numeric_p = float(p_value)

    if coefficient > 0:
        direction = "positive"
    elif coefficient < 0:
        direction = "negative"
    else:
        direction = "zero"

    significance = classify_significance(numeric_p)

    print(f"\nPredictor      : {predictor}")
    print(f"Coefficient β  : {coefficient:.4f}")
    print(f"Direction      : {direction}")
    print(f"p-value        : {p_value}")
    print(f"Interpretation : {significance}")

# --------------------------------------------------------------
# SIGNIFICANT PREDICTORS
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("STATISTICALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

significant_rows = []

for _, row in df.iterrows():

    p_value = str(row["p-value"])

    if "<0.001" in p_value:
        numeric_p = 0.0001
    else:
        numeric_p = float(p_value)

    if numeric_p < 0.05:
        significant_rows.append(row)

if significant_rows:

    for row in significant_rows:

        direction = (
            "positive"
            if row["Coefficient (β)"] > 0
            else "negative"
        )

        print(
            f"{row['Predictor']:<35} "
            f"β = {row['Coefficient (β)']:.4f} | "
            f"p = {row['p-value']} | "
            f"{direction}"
        )

else:

    print("No statistically significant predictors identified.")

# --------------------------------------------------------------
# MARGINALLY SIGNIFICANT PREDICTORS
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("MARGINALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

marginal_found = False

for _, row in df.iterrows():

    p_value = str(row["p-value"])

    if "<0.001" in p_value:
        numeric_p = 0.0001
    else:
        numeric_p = float(p_value)

    if 0.05 <= numeric_p < 0.10:

        marginal_found = True

        direction = (
            "positive"
            if row["Coefficient (β)"] > 0
            else "negative"
        )

        print(
            f"{row['Predictor']:<35} "
            f"β = {row['Coefficient (β)']:.4f} | "
            f"p = {row['p-value']} | "
            f"{direction}"
        )

if not marginal_found:

    print("No marginally significant predictors identified.")

# --------------------------------------------------------------
# NON-SIGNIFICANT PREDICTORS
# --------------------------------------------------------------

print("\n" + "-" * 70)
print("NON-STATISTICALLY SIGNIFICANT PREDICTORS")
print("-" * 70)

non_significant_found = False

for _, row in df.iterrows():

    p_value = str(row["p-value"])

    if "<0.001" in p