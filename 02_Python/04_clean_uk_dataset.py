import pyreadstat
import pandas as pd
import numpy as np
import os

# ============================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# CLEAN UK ANALYTICAL DATASET
# ============================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("CLEANING UK ANALYTICAL DATASET")
print("=" * 70)


# ------------------------------------------------------------
# 1. FILE PATHS
# ------------------------------------------------------------

input_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\01_Raw_Data\ESS11e04_2.sav"
)

output_folder = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed"
)

output_file = os.path.join(
    output_folder,
    "uk_workforce_analysis_clean.csv"
)

quality_file = os.path.join(
    output_folder,
    "uk_workforce_data_quality_report.csv"
)

os.makedirs(output_folder, exist_ok=True)


# ------------------------------------------------------------
# 2. READ ORIGINAL SPSS DATA WITH PYREADSTAT
# ------------------------------------------------------------

print("\nReading original ESS SPSS dataset...")

df, meta = pyreadstat.read_sav(
    input_file,
    apply_value_formats=False
)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df):,}")


# ------------------------------------------------------------
# 3. VARIABLES USED IN OUR ANALYSIS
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

    # Values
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
# 4. SELECT VARIABLES
# ------------------------------------------------------------

analysis_df = df[variables].copy()

print("\nSelected variables")
print("-" * 70)

print(f"Variables selected : {len(analysis_df.columns):,}")


# ------------------------------------------------------------
# 5. FILTER UNITED KINGDOM
# ------------------------------------------------------------

analysis_df = analysis_df[
    analysis_df["cntry"] == "GB"
].copy()

print("\nUK filtering")
print("-" * 70)

print(f"UK respondents : {len(analysis_df):,}")


# ------------------------------------------------------------
# 6. IDENTIFY ESS SPECIAL MISSING CODES
# ------------------------------------------------------------

print("\nInspecting special ESS response codes")
print("-" * 70)

special_codes = [77, 88, 99, 777, 888, 999, 7777, 8888, 9999]

conversion_summary = []


# ------------------------------------------------------------
# 7. CONVERT SPECIAL CODES TO NaN
# ------------------------------------------------------------

for column in analysis_df.columns:

    if pd.api.types.is_numeric_dtype(analysis_df[column]):

        before = analysis_df[column].notna().sum()

        converted = 0

        for code in special_codes:
            count = (analysis_df[column] == code).sum()

            if count > 0:
                analysis_df.loc[
                    analysis_df[column] == code,
                    column
                ] = np.nan

                converted += count

        after = analysis_df[column].notna().sum()

        if converted > 0:
            conversion_summary.append({
                "Variable": column,
                "Special_Codes_Converted": converted,
                "Valid_Values_Before": before,
                "Valid_Values_After": after
            })


# ------------------------------------------------------------
# 8. REPORT CONVERSIONS
# ------------------------------------------------------------

print(
    f"Variables containing converted special codes: "
    f"{len(conversion_summary):,}"
)

if conversion_summary:

    conversion_df = pd.DataFrame(conversion_summary)

    print(
        conversion_df.to_string(index=False)
    )

else:

    print("No numeric special codes detected.")


# ------------------------------------------------------------
# 9. MISSING DATA QUALITY REPORT
# ------------------------------------------------------------

print("\nCreating data-quality report")
print("-" * 70)

quality = pd.DataFrame({
    "Variable": analysis_df.columns,
    "Valid_Count": analysis_df.notna().sum(),
    "Missing_Count": analysis_df.isna().sum(),
})

quality["Valid_Percent"] = (
    quality["Valid_Count"]
    / len(analysis_df)
    * 100
).round(2)

quality["Missing_Percent"] = (
    quality["Missing_Count"]
    / len(analysis_df)
    * 100
).round(2)

quality = quality.sort_values(
    "Missing_Percent",
    ascending=False
)

quality.to_csv(
    quality_file,
    index=False,
    encoding="utf-8-sig"
)


# ------------------------------------------------------------
# 10. DISPLAY DATA QUALITY
# ------------------------------------------------------------

print(
    quality.head(25)
    .to_string(index=False)
)


# ------------------------------------------------------------
# 11. CHECK RESPONDENT IDS
# ------------------------------------------------------------

print("\nRespondent validation")
print("-" * 70)

print(
    f"Respondents           : {len(analysis_df):,}"
)

print(
    f"Unique respondent IDs : "
    f"{analysis_df['idno'].nunique():,}"
)

print(
    f"Duplicate IDs         : "
    f"{analysis_df['idno'].duplicated().sum():,}"
)


# ------------------------------------------------------------
# 12. CHECK COUNTRY
# ------------------------------------------------------------

print("\nCountry validation")
print("-" * 70)

print(
    analysis_df["cntry"]
    .value_counts(dropna=False)
    .to_string()
)


# ------------------------------------------------------------
# 13. EXPORT CLEAN DATASET
# ------------------------------------------------------------

analysis_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)


# ------------------------------------------------------------
# 14. COMPLETION
# ------------------------------------------------------------

print("\n" + "=" * 70)
print("CLEANING COMPLETE")
print("=" * 70)

print("\nClean dataset:")
print(output_file)

print("\nData-quality report:")
print(quality_file)

print("\nThe UK dataset is now ready for statistical preparation.")