import os
import pandas as pd
import pyreadstat

# ============================================================
# ESS11 DATASET INSPECTION
# ============================================================

print("=" * 70)
print("EUROPEAN SOCIAL SURVEY - ROUND 11")
print("DATASET RECONNAISSANCE")
print("=" * 70)

# ------------------------------------------------------------
# 1. Locate the SPSS file
# ------------------------------------------------------------

raw_data_folder = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\01_Raw_Data"

sav_files = [
    file for file in os.listdir(raw_data_folder)
    if file.lower().endswith(".sav")
]

if not sav_files:
    print("\nERROR: No .sav file found in 01_Raw_Data.")
    raise SystemExit

sav_file = os.path.join(raw_data_folder, sav_files[0])

print(f"\nSPSS file found:")
print(sav_files[0])

# ------------------------------------------------------------
# 2. Read the SPSS dataset
# ------------------------------------------------------------

df, meta = pyreadstat.read_sav(sav_file)

# ------------------------------------------------------------
# 3. Basic dataset information
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("1. DATASET SIZE")
print("=" * 70)

print(f"Rows       : {df.shape[0]:,}")
print(f"Columns    : {df.shape[1]:,}")

# ------------------------------------------------------------
# 4. Variable names
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("2. VARIABLE NAMES")
print("=" * 70)

for variable in df.columns:
    print(variable)

# ------------------------------------------------------------
# 5. Variable labels
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("3. VARIABLE LABELS")
print("=" * 70)

for variable, label in meta.column_names_to_labels.items():
    print(f"{variable:<20} : {label}")

# ------------------------------------------------------------
# 6. Country information
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("4. COUNTRY VARIABLE CHECK")
print("=" * 70)

if "cntry" in df.columns:
    print(df["cntry"].value_counts(dropna=False))

else:
    print("Variable 'cntry' was not found.")

# ------------------------------------------------------------
# 7. Search variable labels for potentially relevant topics
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("5. POTENTIALLY RELEVANT VARIABLES")
print("=" * 70)

keywords = [
    "job",
    "work",
    "employment",
    "occupation",
    "hours",
    "satisfaction",
    "satisfied",
    "education",
    "income",
    "financial",
    "wellbeing",
    "well-being"
]

for variable, label in meta.column_names_to_labels.items():

    label_lower = str(label).lower()

    if any(keyword in label_lower for keyword in keywords):
        print(f"{variable:<20} : {label}")

# ------------------------------------------------------------
# 8. Missing-value overview
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("6. MISSING DATA OVERVIEW")
print("=" * 70)

missing = df.isna().sum()

missing_summary = (
    pd.DataFrame({
        "Variable": missing.index,
        "Missing_Count": missing.values,
        "Missing_Percent": (missing.values / len(df)) * 100
    })
    .sort_values("Missing_Percent", ascending=False)
)

print(missing_summary.head(20).to_string(index=False))

print("\n" + "=" * 70)
print("INSPECTION COMPLETE")
print("=" * 70)