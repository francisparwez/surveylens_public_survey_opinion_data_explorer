
# ============================================================
# SurveyLens - Public Survey & Opinion Data Explorer
# Week 4: Interactive Streamlit Dashboard
# ============================================================

from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SurveyLens | Income Explorer",
    page_icon="📊",
    layout="wide"
)


# ============================================================
# 2. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "survey_clean.csv"
)

MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "logistic_regression_pipeline.joblib"
)


# ============================================================
# 3. LOAD DATASET AND MODEL
# ============================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    df = load_data()
    model = load_model()

except FileNotFoundError as error:
    st.error(f"Required project file not found: {error}")
    st.stop()

except Exception as error:
    st.error(f"Unable to load project data or model: {error}")
    st.stop()


# ============================================================
# 4. DASHBOARD HEADER
# ============================================================

st.title("📊 SurveyLens")

st.subheader("Public Survey & Opinion Data Explorer")

st.write(
    """
    Explore demographic, educational and employment-related
    characteristics associated with income using the UCI
    Adult Census Income Dataset.

    This dashboard combines exploratory data analysis,
    statistical summaries and machine learning predictions.
    """
)

st.divider()


# ============================================================
# 5. DATASET OVERVIEW
# ============================================================

st.header("Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Records",
    f"{len(df):,}"
)

col2.metric(
    "Total Features",
    len(df.columns)
)

col3.metric(
    "Income <=50K",
    f"{(df['income'] == '<=50k').sum():,}"
)

col4.metric(
    "Income >50K",
    f"{(df['income'] == '>50k').sum():,}"
)

st.divider()


# ============================================================
# 6. SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔎 Dashboard Filters")

filter_columns = [
    "workclass",
    "education",
    "sex"
]

filtered_df = df.copy()

for column in filter_columns:

    options = sorted(
        df[column].dropna().unique().tolist()
    )

    selected_values = st.sidebar.multiselect(
        f"Select {column.replace('_', ' ').title()}",
        options=options,
        default=options
    )

    if selected_values:

        filtered_df = filtered_df[
            filtered_df[column].isin(selected_values)
        ]

    else:

        filtered_df = filtered_df.iloc[0:0]


# ============================================================
# 7. FILTERED DATA SUMMARY
# ============================================================

st.header("Filtered Survey Results")

st.write(
    f"Records matching the selected filters: "
    f"**{len(filtered_df):,}**"
)

if filtered_df.empty:

    st.warning(
        "No records match your selected filters. "
        "Please select at least one value for each filter."
    )

else:

    # ========================================================
    # 8. INCOME DISTRIBUTION
    # ========================================================

    st.subheader("Income Distribution")

    income_counts = (
        filtered_df["income"]
        .value_counts()
        .reindex(["<=50k", ">50k"], fill_value=0)
    )

    st.bar_chart(income_counts)

    st.caption(
        "Income category distribution based on the selected filters."
    )


    # ========================================================
    # 9. INCOME DISTRIBUTION ACROSS AGE GROUPS
    # ========================================================

    st.subheader("Income Distribution Across Age Groups")

    age_income = pd.crosstab(
        filtered_df["age_group"],
        filtered_df["income"]
    )

    age_income = age_income.reindex(
        columns=["<=50k", ">50k"],
        fill_value=0
    )

    st.bar_chart(age_income)

    st.caption(
        "Comparison of income categories across the engineered age groups."
    )


    # ========================================================
    # 10. GROUPED STATISTICS
    # ========================================================

    st.subheader("Grouped Statistics by Income")

    numeric_columns = [
        "age",
        "education_num",
        "hours_per_week",
        "capital_gain",
        "capital_loss"
    ]

    grouped_statistics = (
        filtered_df
        .groupby("income")[numeric_columns]
        .mean()
        .round(2)
    )

    st.dataframe(
        grouped_statistics,
        width="stretch"
    )
    
# Download filtered survey data

st.subheader("📥 Download Survey Data")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset (CSV)",
    data=csv_data,
    file_name="surveylens_filtered_data.csv",
    mime="text/csv",
    width="stretch"
)


# ============================================================
# 11. MODEL PERFORMANCE
# ============================================================

st.divider()

st.header("📈 Logistic Regression Model Performance")

st.write(
    """
    Evaluation results from the Logistic Regression classifier
    trained during Week 3 using the UCI Adult Census Income Dataset.
    """
)

metric1, metric2, metric3, metric4 = st.columns(4)

metric1.metric("Accuracy", "85.60%")
metric2.metric("Precision (>50K)", "73.97%")
metric3.metric("Recall (>50K)", "61.99%")
metric4.metric("F1-Score (>50K)", "67.45%")

st.subheader("Confusion Matrix")

CONFUSION_MATRIX_PATH = (
    PROJECT_ROOT
    / "plots"
    / "05_confusion_matrix_education_income.png"
)

if CONFUSION_MATRIX_PATH.exists():

    st.image(
        str(CONFUSION_MATRIX_PATH),
        caption="Logistic Regression - Confusion Matrix",
        width="stretch"
    )

else:

    st.warning("Confusion matrix image was not found.")

st.caption(
    """
    The model identifies the <=50K income category more effectively
    than the >50K category. Recall for the >50K category is 61.99%.
    """
)


st.subheader("Understanding the Model Results")

st.markdown("""
- **Accuracy (85.60%):** The proportion of all test predictions
  that were correct.
- **Precision (73.97%):** Of the individuals predicted to earn
  >50K, approximately 74% actually belonged to that category.
- **Recall (61.99%):** The model identified approximately 62%
  of actual >50K individuals.
- **F1-score (67.45%):** The balance between precision and recall.

The model performs better at identifying the <=50K category.
Class imbalance may contribute to this difference.
""")

# ============================================================
# 12. LOGISTIC REGRESSION MODEL PREDICTION
# ============================================================

st.divider()

st.header("🤖 Income Prediction")

st.write(
    """
    Enter demographic, educational and employment-related
    information to predict an income category using the
    trained Logistic Regression model.
    """
)

with st.form("income_prediction_form"):

    # --------------------------------------------------------
    # Numerical Inputs
    # --------------------------------------------------------

    st.subheader("Numerical Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        age = st.number_input(
            "Age",
            min_value=17,
            max_value=100,
            value=35
        )

        fnlwgt = st.number_input(
            "Final Weight (fnlwgt)",
            min_value=1,
            value=int(df["fnlwgt"].median())
        )

    with col2:

        education_num = st.number_input(
            "Education Number",
            min_value=1,
            max_value=16,
            value=10
        )

        capital_gain = st.number_input(
            "Capital Gain",
            min_value=0,
            value=0
        )

    with col3:

        capital_loss = st.number_input(
            "Capital Loss",
            min_value=0,
            value=0
        )

        hours_per_week = st.number_input(
            "Hours Per Week",
            min_value=1,
            max_value=99,
            value=40
        )


    # --------------------------------------------------------
    # Categorical Inputs
    # --------------------------------------------------------

    st.subheader("Categorical Information")

    categorical_features = [
        "workclass",
        "education",
        "marital_status",
        "occupation",
        "relationship",
        "race",
        "sex",
        "native_country"
    ]

    selected_categories = {}

    category_columns = st.columns(2)

    for i, feature in enumerate(categorical_features):

        options = sorted(
            df[feature].dropna().unique().tolist()
        )

        with category_columns[i % 2]:

            selected_categories[feature] = st.selectbox(
                feature.replace("_", " ").title(),
                options=options
            )


    # --------------------------------------------------------
    # Prediction Button
    # --------------------------------------------------------

    predict_button = st.form_submit_button(
        "Predict Income",
        type="primary",
        width="stretch"
    )


# ============================================================
# 13. DISPLAY PREDICTION RESULTS
# ============================================================

if predict_button:

    input_data = {
        "age": age,
        "fnlwgt": fnlwgt,
        "education_num": education_num,
        "capital_gain": capital_gain,
        "capital_loss": capital_loss,
        "hours_per_week": hours_per_week,
        **selected_categories
    }

    input_df = pd.DataFrame([input_data])

    try:

        prediction = model.predict(input_df)[0]

        probabilities = model.predict_proba(input_df)[0]

        st.divider()

        st.subheader("Prediction Result")

        if prediction == 1:

            st.success(
                "Predicted Income Category: >50K"
            )

        else:

            st.info(
                "Predicted Income Category: <=50K"
            )

        result_col1, result_col2 = st.columns(2)

        result_col1.metric(
            "Probability of <=50K",
            f"{probabilities[0] * 100:.2f}%"
        )

        result_col2.metric(
            "Probability of >50K",
            f"{probabilities[1] * 100:.2f}%"
        )

        st.caption(
            """
            These are model-estimated probabilities based on
            patterns learned from the historical training dataset.
            They are not guarantees of actual income.
            """
        )

    except Exception as error:

        st.error(
            f"Prediction could not be generated: {error}"
        )


# ============================================================
# 14. PROJECT FOOTER
# ============================================================

st.divider()

st.caption(
    "SurveyLens | SkillMe Data Science Internship | "
    "UCI Adult Census Income Dataset"
)

st.info(
    """
    **Disclaimer:** SurveyLens is an educational data science
    project. Predictions are based on historical census data
    and should not be interpreted as verified income assessments
    or used for consequential decisions.
    """
)