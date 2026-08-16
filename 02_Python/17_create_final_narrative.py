import os
import pandas as pd

# ================================================================
# UK ESS WORKFORCE STATISTICAL ANALYSIS
# FINAL ANALYTICAL NARRATIVE
# ================================================================

print("=" * 70)
print("UK ESS WORKFORCE STATISTICAL ANALYSIS")
print("FINAL ANALYTICAL NARRATIVE")
print("=" * 70)

# ----------------------------------------------------------------
# PATHS
# ----------------------------------------------------------------

BASE_DIR = r"C:\Users\Hp\Desktop\NM\UK_ESS_Workforce_Statistical_Analysis"

PROCESSED_DIR = os.path.join(
    BASE_DIR,
    "03_Data_Processed"
)

REPORT_DIR = os.path.join(
    PROCESSED_DIR,
    "Final_Statistical_Report"
)

os.makedirs(REPORT_DIR, exist_ok=True)

# ----------------------------------------------------------------
# READ FINAL OUTPUTS
# ----------------------------------------------------------------

print()
print("Reading final analytical outputs...")

model_summary = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "05_final_model_summary.csv"
    )
)

regression = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "01_final_regression_table.csv"
    )
)

model_comparison = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "02_model_comparison.csv"
    )
)

diagnostics = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "03_regression_diagnostics.csv"
    )
)

significant = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "06_significant_predictors.csv"
    )
)

marginal = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "08_marginally_significant_predictors.csv"
    )
)

non_significant = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "07_non_significant_predictors.csv"
    )
)

executive = pd.read_csv(
    os.path.join(
        REPORT_DIR,
        "09_executive_findings.csv"
    )
)

print("Final regression rows :", len(regression))
print("Model comparison rows :", len(model_comparison))
print("Diagnostic rows       :", len(diagnostics))
print("Executive findings    :", len(executive))

# ----------------------------------------------------------------
# EXTRACT MODEL INFORMATION
# ----------------------------------------------------------------

def get_value(df, metric):
    row = df[df["Metric"] == metric]

    if len(row) == 0:
        return "N/A"

    return row.iloc[0]["Value"]


outcome = get_value(
    model_summary,
    "Outcome variable"
)

model_name = get_value(
    model_summary,
    "Model"
)

sample_size = get_value(
    model_summary,
    "Sample size"
)

r_squared = get_value(
    model_summary,
    "R-squared"
)

adjusted_r_squared = get_value(
    model_summary,
    "Adjusted R-squared"
)

standard_errors = get_value(
    model_summary,
    "Standard errors"
)

regression_type = get_value(
    model_summary,
    "Regression type"
)

# ----------------------------------------------------------------
# IDENTIFY KEY PREDICTORS
# ----------------------------------------------------------------

def get_predictor_row(df, predictor):
    rows = df[df["Predictor"] == predictor]

    if len(rows) == 0:
        return None

    return rows.iloc[0]


economy = get_predictor_row(
    regression,
    "Satisfaction with economy"
)

income = get_predictor_row(
    regression,
    "Household income decile"
)

education = get_predictor_row(
    regression,
    "Satisfaction with education"
)

age = get_predictor_row(
    regression,
    "Age"
)

government = get_predictor_row(
    regression,
    "Satisfaction with government"
)

female = get_predictor_row(
    regression,
    "Female"
)

# ----------------------------------------------------------------
# SAFE VALUE FUNCTIONS
# ----------------------------------------------------------------

def coefficient(row):
    if row is None:
        return "N/A"
    return f"{float(row['Coefficient (β)']):.4f}"


def pvalue(row):
    if row is None:
        return "N/A"

    value = str(row["p-value"])

    return value


# ----------------------------------------------------------------
# CREATE NARRATIVE
# ----------------------------------------------------------------

print()
print("-" * 70)
print("CREATING FINAL NARRATIVE")
print("-" * 70)

narrative = f"""
UK ESS WORKFORCE STATISTICAL ANALYSIS
FINAL ANALYTICAL REPORT

1. OVERVIEW

This analysis examines factors associated with satisfaction with life
among respondents in the UK European Social Survey workforce dataset.

The final analytical model is the Full Core Model and uses
{sample_size} complete cases. The dependent variable is
{outcome}.

The analysis was conducted using Ordinary Least Squares (OLS)
regression. Because the diagnostic analysis identified evidence of
heteroskedasticity, HC3 heteroskedasticity-robust standard errors were
used for the final inferential interpretation.

2. MODEL SPECIFICATION

The Full Core Model incorporates demographic, economic, employment and
institutional-satisfaction variables.

The predictors included in the final model were:

- Age
- Female
- Years of education
- Household income decile
- Employment status
- Weekly work hours
- Satisfaction with the economy
- Satisfaction with government
- Satisfaction with democracy
- Satisfaction with education

The model therefore examines life satisfaction while considering
multiple dimensions of respondents' socioeconomic and institutional
circumstances simultaneously.

3. MODEL PERFORMANCE

The Full Core Model has an R-squared of {r_squared}, meaning that the
model accounts for approximately 18.6% of the observed variation in
life satisfaction in the analytical sample.

The adjusted R-squared is {adjusted_r_squared}, indicating that the
model retains approximately 17.8% explanatory power after accounting
for the number of predictors.

The model should therefore be regarded as having modest explanatory
power. Life satisfaction is a complex outcome influenced by many
factors, and the variables included in this model explain a meaningful
but limited proportion of its variation.

4. MODEL DEVELOPMENT

The analysis examined four progressively broader model specifications.

The demographic model explained approximately 1.4% of the variation in
life satisfaction.

The economic and work model increased explanatory power to
approximately 6.6%.

The institutional satisfaction model increased explanatory power to
approximately 13.4%.

The Full Core Model produced the highest R-squared at approximately
18.6%.

These results indicate that institutional and socioeconomic variables
add substantial explanatory information beyond basic demographic
characteristics.

Because the models were estimated using different complete-case
sample sizes, the changes in R-squared should be interpreted
descriptively rather than as definitive tests of incremental
contribution.

5. KEY STATISTICALLY SIGNIFICANT FINDINGS

Satisfaction with the economy is the strongest statistically
significant predictor in the final model. Its coefficient is
β = {coefficient(economy)} with p = {pvalue(economy)}.

The positive coefficient indicates that higher satisfaction with the
economy is associated with higher satisfaction with life, holding the
other predictors constant.

Household income decile is also positively associated with life
satisfaction. Its coefficient is β = {coefficient(income)} with
p = {pvalue(income)}.

This indicates that respondents in higher household income deciles
tend to report higher life satisfaction after controlling for the
other variables in the model.

Satisfaction with education is positively associated with life
satisfaction, with β = {coefficient(education)} and
p = {pvalue(education)}.

Age is also positively associated with life satisfaction, with
β = {coefficient(age)} and p = {pvalue(age)}.

6. MARGINALLY SIGNIFICANT FINDINGS

Satisfaction with government shows marginal statistical evidence of
a positive association with life satisfaction. The coefficient is
β = {coefficient(government)} with p = {pvalue(government)}.

Female respondents also show marginal statistical evidence of higher
life satisfaction relative to the reference category, with
β = {coefficient(female)} and p = {pvalue(female)}.

These relationships should be described as marginal rather than
statistically significant at the conventional 5% threshold.

7. NON-SIGNIFICANT PREDICTORS

Years of education, employment status, weekly work hours and
satisfaction with democracy were not statistically significant in the
Full Core Model.

This does not mean that these variables have no relationship with
life satisfaction in the wider population. Rather, the analysis does
not provide sufficient statistical evidence of an independent
association after the other variables included in this model are
controlled for.

8. REGRESSION DIAGNOSTICS

The diagnostic analysis identified two important issues.

First, the residuals deviated from normality.

Second, the Breusch-Pagan test indicated evidence of
heteroskedasticity.

The multicollinearity diagnostics were more reassuring. The maximum
VIF among the substantive predictors was approximately 2.48, which
does not indicate problematic multicollinearity.

Influential-observation screening identified some observations that
warrant attention, although the maximum Cook's distance remained
relatively small.

Because heteroskedasticity was detected, HC3 robust standard errors
were used in the final regression inference.

9. INTERPRETATION OF THE RESULTS

The results indicate that economic perceptions, household income,
satisfaction with education and age are positively associated with
overall life satisfaction in the final model.

Among the statistically significant predictors, satisfaction with the
economy has the largest coefficient. This suggests that perceptions
of the broader economic environment may be particularly important for
understanding differences in reported life satisfaction.

Household income also demonstrates a substantial positive association,
highlighting the importance of economic circumstances at the
individual or household level.

The positive association between satisfaction with education and life
satisfaction suggests that perceptions of educational conditions may
also form part of the wider institutional and social environment
associated with subjective wellbeing.

10. LIMITATIONS

The analysis is observational and cross-sectional. Consequently, the
regression coefficients should be interpreted as associations rather
than causal effects.

The presence of missing data resulted in different complete-case
sample sizes across the four models.

The R-squared value also demonstrates that a substantial proportion
of variation in life satisfaction remains unexplained by the variables
included in the model.

Finally, statistical significance should not be interpreted as
equivalent to substantive or practical importance. The size and
context of each association should also be considered.

11. FINAL CONCLUSION

The UK ESS workforce analysis provides evidence that life satisfaction
is associated with a combination of economic, demographic and
institutional factors.

The strongest statistically significant associations in the Full Core
Model are satisfaction with the economy, household income decile,
satisfaction with education and age.

The analysis also demonstrates the importance of conducting regression
diagnostics before interpreting statistical results. Evidence of
heteroskedasticity led to the use of HC3 robust standard errors,
providing more reliable statistical inference under the observed
conditions.

Overall, the analysis demonstrates a complete statistical workflow
from model development and diagnostic testing through robust
regression, interpretation and executive reporting.
"""

# ----------------------------------------------------------------
# SAVE TEXT REPORT
# ----------------------------------------------------------------

output_path = os.path.join(
    REPORT_DIR,
    "11_final_analytical_narrative.txt"
)

with open(
    output_path,
    "w",
    encoding="utf-8"
) as file:

    file.write(
        narrative.strip()
    )

# ----------------------------------------------------------------
# DISPLAY SUMMARY
# ----------------------------------------------------------------

print()
print("-" * 70)
print("FINAL ANALYTICAL NARRATIVE CREATED")
print("-" * 70)

print()
print("Output file:")
print(output_path)

print()
print("Sections included:")
print("1. Overview")
print("2. Model specification")
print("3. Model performance")
print("4. Model development")
print("5. Statistically significant findings")
print("6. Marginally significant findings")
print("7. Non-significant predictors")
print("8. Regression diagnostics")
print("9. Interpretation")
print("10. Limitations")
print("11. Final conclusion")

print()
print("=" * 70)
print("FINAL ANALYTICAL NARRATIVE COMPLETE")
print("=" * 70)