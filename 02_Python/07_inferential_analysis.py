import pandas as pd
import statsmodels.api as sm
from pathlib import Path

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("INFERENTIAL REGRESSION ANALYSIS")
print("=" * 70)

# ----------------------------------------------------------------------
# PATHS
# ----------------------------------------------------------------------

BASE_DIR = Path(r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis")

INPUT_FILE = BASE_DIR / "03_Data_Processed" / "uk_workforce_statistical_dataset.csv"
OUTPUT_DIR = BASE_DIR / "03_Data_Processed"

# ----------------------------------------------------------------------
# READ DATA
# ----------------------------------------------------------------------

print("\nReading statistical dataset...")
df = pd.read_csv(INPUT_FILE)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df):,}")

# ----------------------------------------------------------------------
# HELPER FUNCTION
# ----------------------------------------------------------------------

def run_model(data, outcome, predictors, model_name):

    print("\n" + "-" * 70)
    print(model_name)
    print("-" * 70)

    required = [outcome] + predictors

    model_data = data[required].dropna()

    print(f"Variables used : {len(predictors)} predictors")
    print(f"Complete cases  : {len(model_data):,}")

    if len(model_data) == 0:
        print("No complete observations available.")
        return None

    X = model_data[predictors]
    y = model_data[outcome]

    # Add intercept
    X = sm.add_constant(X)

    model = sm.OLS(y, X).fit()

    print("\nRegression results:")
    print(model.summary())

    results = pd.DataFrame({
        "Model": model_name,
        "Variable": model.params.index,
        "Coefficient": model.params.values,
        "Standard_Error": model.bse.values,
        "t_value": model.tvalues.values,
        "p_value": model.pvalues.values,
        "N": int(model.nobs),
        "R_squared": model.rsquared,
        "Adjusted_R_squared": model.rsquared_adj
    })

    return results


# ----------------------------------------------------------------------
# OUTCOME VARIABLE
# ----------------------------------------------------------------------

OUTCOME = "stflife"

print("\nOutcome variable")
print("-" * 70)
print("stflife : Satisfaction with life as a whole")


# ----------------------------------------------------------------------
# MODEL 1 — DEMOGRAPHIC
# ----------------------------------------------------------------------

model1_predictors = [
    "agea",
    "female",
    "eduyrs"
]

model1 = run_model(
    df,
    OUTCOME,
    model1_predictors,
    "Model 1 - Demographic"
)


# ----------------------------------------------------------------------
# MODEL 2 — ECONOMIC / WORK
# ----------------------------------------------------------------------

model2_predictors = [
    "agea",
    "female",
    "eduyrs",
    "hinctnta",
    "employed",
    "work_hours"
]

model2 = run_model(
    df,
    OUTCOME,
    model2_predictors,
    "Model 2 - Economic and Work"
)


# ----------------------------------------------------------------------
# MODEL 3 — INSTITUTIONAL SATISFACTION
# ----------------------------------------------------------------------

model3_predictors = [
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu"
]

model3 = run_model(
    df,
    OUTCOME,
    model3_predictors,
    "Model 3 - Institutional Satisfaction"
)


# ----------------------------------------------------------------------
# MODEL 4 — FULL CORE MODEL
# ----------------------------------------------------------------------

model4_predictors = [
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

model4 = run_model(
    df,
    OUTCOME,
    model4_predictors,
    "Model 4 - Full Core Model"
)


# ----------------------------------------------------------------------
# COMBINE RESULTS
# ----------------------------------------------------------------------

results_list = [
    x for x in [model1, model2, model3, model4]
    if x is not None
]

if results_list:

    regression_results = pd.concat(
        results_list,
        ignore_index=True
    )

    output_file = OUTPUT_DIR / "uk_workforce_regression_results.csv"

    regression_results.to_csv(
        output_file,
        index=False
    )

    # ------------------------------------------------------------------
    # MODEL SUMMARY
    # ------------------------------------------------------------------

    model_summary = []

    for name, result in [
        ("Model 1 - Demographic", model1),
        ("Model 2 - Economic and Work", model2),
        ("Model 3 - Institutional Satisfaction", model3),
        ("Model 4 - Full Core Model", model4)
    ]:

        if result is not None:
            model_summary.append({
                "Model": name,
                "N": int(result["N"].iloc[0]),
                "R_squared": result["R_squared"].iloc[0],
                "Adjusted_R_squared": result["Adjusted_R_squared"].iloc[0]
            })

    model_summary_df = pd.DataFrame(model_summary)

    summary_file = OUTPUT_DIR / "uk_workforce_model_summary.csv"

    model_summary_df.to_csv(
        summary_file,
        index=False
    )

    print("\n" + "=" * 70)
    print("INFERENTIAL ANALYSIS COMPLETE")
    print("=" * 70)

    print("\nRegression results:")
    print(output_file)

    print("\nModel summary:")
    print(summary_file)

    print("\nModel comparison")
    print("-" * 70)
    print(model_summary_df.to_string(index=False))

else:

    print("\nNo regression models were successfully estimated.")