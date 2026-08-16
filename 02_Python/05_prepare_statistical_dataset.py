import pandas as pd
import numpy as np

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("PREPARING STATISTICAL ANALYSIS DATASET")
print("=" * 70)

# -------------------------------------------------------------------
# 1. READ CLEAN DATASET
# -------------------------------------------------------------------

input_file = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_workforce_analysis_clean.csv"

output_file = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis\03_Data_Processed\uk_workforce_statistical_dataset.csv"

print("\nReading cleaned UK dataset...")

df = pd.read_csv(input_file)

print(f"Rows loaded    : {len(df):,}")
print(f"Columns loaded : {len(df):,}")

# -------------------------------------------------------------------
# 2. DEFINE STATISTICAL VARIABLES
# -------------------------------------------------------------------

variables = [
    # Identification / geography
    "cntry",

    # Demographics
    "agea",
    "gndr",
    "eduyrs",
    "eisced",
    "edulvlb",
    "hinctnta",
    "chldhhe",

    # Employment status
    "pdwrk",
    "edctn",
    "uempla",
    "uempli",
    "hswrk",

    # Employment history
    "pdjobev",
    "pdjobyr",
    "uemp3m",
    "uemp5yr",
    "uemp12m",

    # Employment characteristics
    "emplrel",
    "wrkctra",
    "isco08",
    "tporgwk",
    "njbspv",

    # Working hours / autonomy
    "wkhct",
    "wkhtot",
    "wkdcorga",
    "crpdwk",

    # Workplace exposure
    "jbexpvi",
    "jbexpti",
    "jbexpml",
    "jbexpmc",
    "jbexevl",
    "jbexevh",
    "jbexevc",
    "jbexera",
    "jbexecp",
    "jbexebs",

    # Gender and workplace equality
    "trwrkmw",
    "trwkcnt",
    "eqwrkbg",
    "eqpaybg",
    "freinsw",
    "fineqpy",
    "wlespdm",
    "wexashr",

    # Household economic conditions
    "hincsrca",
    "hincfel",
    "fnsdfml",

    # Country perceptions
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu",

    # Life satisfaction
    "stflife",

    # Social attitudes
    "gincdif",
    "iphlppla",
]

# -------------------------------------------------------------------
# 3. CHECK VARIABLES
# -------------------------------------------------------------------

available = [v for v in variables if v in df.columns]
missing = [v for v in variables if v not in df.columns]

print("\nVariable selection")
print("-" * 70)
print(f"Requested variables : {len(variables)}")
print(f"Available variables : {len(available)}")
print(f"Missing variables   : {len(missing)}")

if missing:
    print("\nMissing variables:")
    for v in missing:
        print(f"  {v}")

# Keep only available variables
analysis = df[available].copy()

# -------------------------------------------------------------------
# 4. CREATE DERIVED VARIABLES
# -------------------------------------------------------------------

print("\nCreating derived statistical variables")
print("-" * 70)

# Age squared for potential nonlinear regression effects
if "agea" in analysis.columns:
    analysis["age_squared"] = analysis["agea"] ** 2

# Approximate weekly work hours
# Prefer total normally worked hours including overtime
if "wkhtot" in analysis.columns:
    analysis["work_hours"] = analysis["wkhtot"]
elif "wkhct" in analysis.columns:
    analysis["work_hours"] = analysis["wkhct"]

# Binary gender variable
if "gndr" in analysis.columns:
    analysis["female"] = np.where(
        analysis["gndr"] == 2, 1,
        np.where(analysis["gndr"] == 1, 0, np.nan)
    )

# Employment indicator
employment_components = [
    "pdwrk",
]

if "pdwrk" in analysis.columns:
    analysis["employed"] = np.where(
        analysis["pdwrk"] == 1, 1,
        np.where(analysis["pdwrk"].notna(), 0, np.nan)
    )

# -------------------------------------------------------------------
# 5. MISSING DATA SUMMARY
# -------------------------------------------------------------------

print("\nStatistical dataset missing-data overview")
print("-" * 70)

missing_report = pd.DataFrame({
    "Variable": analysis.columns,
    "Missing_Count": analysis.isna().sum().values,
    "Missing_Percent": (
        analysis.isna().mean().values * 100
    ).round(2)
})

missing_report = missing_report.sort_values(
    "Missing_Percent",
    ascending=False
)

print(missing_report.head(25).to_string(index=False))

# -------------------------------------------------------------------
# 6. CORE VARIABLE VALIDATION
# -------------------------------------------------------------------

print("\nCore outcome variables")
print("-" * 70)

core_variables = [
    "stflife",
    "stfeco",
    "stfgov",
    "stfdem",
    "stfedu",
    "eduyrs",
    "agea",
    "hinctnta",
    "wkhtot",
]

for var in core_variables:
    if var in analysis.columns:
        print(
            f"{var:12} : "
            f"Valid = {analysis[var].notna().sum():,} | "
            f"Missing = {analysis[var].isna().sum():,}"
        )

# -------------------------------------------------------------------
# 7. RESPONDENT VALIDATION
# -------------------------------------------------------------------

print("\nRespondent validation")
print("-" * 70)

print(f"Respondents : {len(analysis):,}")

# -------------------------------------------------------------------
# 8. EXPORT
# -------------------------------------------------------------------

analysis.to_csv(output_file, index=False)

missing_report_file = (
    r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"
    r"\03_Data_Processed\uk_workforce_statistical_missing_report.csv"
)

missing_report.to_csv(
    missing_report_file,
    index=False
)

print("\n" + "=" * 70)
print("STATISTICAL PREPARATION COMPLETE")
print("=" * 70)

print("\nStatistical dataset:")
print(output_file)

print("\nMissing-data report:")
print(missing_report_file)

print("\nThe dataset is now ready for descriptive statistical analysis.")