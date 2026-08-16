import pyreadstat
import pandas as pd
import os

# ============================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# Build Analytical Dataset
# ============================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("BUILDING ANALYTICAL DATASET")
print("=" * 70)

# ------------------------------------------------------------
# 1. FILE PATHS
# ------------------------------------------------------------

input_file = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\01_Raw_Data\ESS11e04_2.sav"

output_folder = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed"

output_file = os.path.join(
    output_folder,
    "uk_ess_workforce_analysis.csv"
)

os.makedirs(output_folder, exist_ok=True)


# ------------------------------------------------------------
# 2. READ SPSS DATA
# ------------------------------------------------------------

print("\nReading ESS SPSS dataset...")

df, meta = pyreadstat.read_sav(input_file)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df):,}")


# ------------------------------------------------------------
# 3. SELECT ANALYTICAL VARIABLES
# ------------------------------------------------------------

variables = [

    # Identification / survey structure
    "cntry",
    "essround",
    "edition",
    "idno",

    # Survey weights
    "dweight",
    "pspwght",
    "pweight",
    "anweight",

    # Workforce / employment
    "pdwrk",
    "mainact",
    "mnactic",
    "crpdwk",
    "pdjobev",
    "pdjobyr",
    "emplrel",
    "wrkctra",
    "estsz",
    "jbspv",
    "njbspv",
    "wkdcorga",
    "iorgact",
    "wkhct",
    "wkhtot",
    "nacer2",
    "tporgwk",
    "isco08",

    # Unemployment / employment history
    "uemp3m",
    "uemp12m",
    "uemp5yr",
    "wrkac6m",

    # Education
    "edulvlb",
    "eisced",
    "eduyrs",

    # Income
    "hincsrca",
    "hinctnta",
    "hincfel",

    # Demographics
    "gndr",
    "agea",
    "agegroup",
    "domicil",

    # Household / family
    "hhmmb",
    "chldhhe",

    # Life and economic satisfaction
    "stflife",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu",

    # Social / wellbeing
    "happy",
    "sclmeet",
    "sclact",
    "ctrlife",

    # Digital / information behaviour
    "nwspol",
    "netusoft",
    "netustm",

    # Gender and workplace equality
    "trwrkmw",
    "trwkcnt",
    "eqwrkbg",
    "eqpaybg",
    "freinsw",
    "fineqpy",
    "wlespdm",
    "wexashr",

    # Values potentially relevant to workforce behaviour
    "likrisk",
    "liklead",
    "sothnds",
    "actcomp",
    "ipcrtiva",
    "impricha",
    "ipeqopta",
    "impdiffa",
    "impfreea",
    "iphlppla",
    "ipsucesa",

]


# ------------------------------------------------------------
# 4. CHECK VARIABLES
# ------------------------------------------------------------

available_variables = [
    variable for variable in variables
    if variable in df.columns
]

missing_variables = [
    variable for variable in variables
    if variable not in df.columns
]

print("\nVariable selection")
print("-" * 70)

print(f"Requested variables : {len(variables)}")
print(f"Available variables : {len(available_variables)}")
print(f"Missing variables   : {len(missing_variables)}")

if missing_variables:
    print("\nVariables not found:")
    for variable in missing_variables:
        print(f"  - {variable}")


# ------------------------------------------------------------
# 5. CREATE ANALYTICAL DATASET
# ------------------------------------------------------------

analysis_df = df[available_variables].copy()

print("\nAnalytical dataset created")
print("-" * 70)

print(f"Rows    : {len(analysis_df):,}")
print(f"Columns : {len(analysis_df.columns):,}")


# ------------------------------------------------------------
# 6. BASIC COUNTRY CHECK
# ------------------------------------------------------------

print("\nCountry distribution")
print("-" * 70)

if "cntry" in analysis_df.columns:
    print(
        analysis_df["cntry"]
        .value_counts(dropna=False)
        .to_string()
    )


# ------------------------------------------------------------
# 7. MISSING DATA CHECK
# ------------------------------------------------------------

print("\nMissing data overview")
print("-" * 70)

missing = pd.DataFrame({
    "Variable": analysis_df.columns,
    "Missing_Count": analysis_df.isna().sum(),
    "Missing_Percent": (
        analysis_df.isna().mean() * 100
    ).round(2)
})

missing = missing.sort_values(
    "Missing_Percent",
    ascending=False
)

print(missing.head(20).to_string(index=False))


# ------------------------------------------------------------
# 8. EXPORT
# ------------------------------------------------------------

analysis_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n" + "=" * 70)
print("EXPORT COMPLETE")
print("=" * 70)

print(f"\nOutput file:")
print(output_file)

print("\nThe analytical dataset is ready for statistical analysis.")