import pandas as pd
import os

# ============================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# FILTER UK RESPONDENTS
# ============================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("CREATING UK-ONLY ANALYTICAL DATASET")
print("=" * 70)


# ------------------------------------------------------------
# 1. FILE PATHS
# ------------------------------------------------------------

input_file = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_ess_workforce_analysis.csv"

output_folder = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed"

output_file = os.path.join(
    output_folder,
    "uk_workforce_analysis.csv"
)


# ------------------------------------------------------------
# 2. READ ANALYTICAL DATASET
# ------------------------------------------------------------

print("\nReading analytical dataset...")

df = pd.read_csv(input_file)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df.columns):,}")


# ------------------------------------------------------------
# 3. CHECK COUNTRY VARIABLE
# ------------------------------------------------------------

print("\nCountry distribution before filtering")
print("-" * 70)

print(
    df["cntry"]
    .value_counts()
    .to_string()
)


# ------------------------------------------------------------
# 4. FILTER UNITED KINGDOM
# ------------------------------------------------------------

uk_df = df[df["cntry"] == "GB"].copy()


# ------------------------------------------------------------
# 5. VALIDATE FILTER
# ------------------------------------------------------------

print("\nUK dataset created")
print("-" * 70)

print(f"UK rows    : {len(uk_df):,}")
print(f"UK columns : {len(uk_df.columns):,}")

print("\nCountry validation:")

print(
    uk_df["cntry"]
    .value_counts(dropna=False)
    .to_string()
)


# ------------------------------------------------------------
# 6. RESPONDENT ID CHECK
# ------------------------------------------------------------

print("\nRespondent ID check")
print("-" * 70)

print(f"Unique respondent IDs : {uk_df['idno'].nunique():,}")

duplicate_ids = uk_df["idno"].duplicated().sum()

print(f"Duplicate respondent IDs : {duplicate_ids:,}")


# ------------------------------------------------------------
# 7. MISSING DATA OVERVIEW
# ------------------------------------------------------------

print("\nUK missing-data overview")
print("-" * 70)

missing = pd.DataFrame({
    "Variable": uk_df.columns,
    "Missing_Count": uk_df.isna().sum(),
    "Missing_Percent": (
        uk_df.isna().mean() * 100
    ).round(2)
})

missing = missing.sort_values(
    "Missing_Percent",
    ascending=False
)

print(
    missing.head(20)
    .to_string(index=False)
)


# ------------------------------------------------------------
# 8. EXPORT UK DATASET
# ------------------------------------------------------------

uk_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)


# ------------------------------------------------------------
# 9. COMPLETION MESSAGE
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("UK DATASET EXPORT COMPLETE")
print("=" * 70)

print("\nOutput file:")
print(output_file)

print("\nThe dataset is now restricted to UK respondents.")