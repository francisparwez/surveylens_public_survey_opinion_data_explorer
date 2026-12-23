# SurveyLens – Public Survey & Opinion Data Explorer

**A Four-Week Data Science Project | SkillMe Internship**

## 📌 Project Overview

SurveyLens is a data science project focused on exploring, cleaning, analysing, and visualising public survey data using Python.

Using the **UCI Adult Census Income Dataset**, the project investigates demographic and employment-related attributes, explores income patterns, performs statistical comparisons, and develops a classification model to predict income categories.

The project concludes with an interactive Streamlit dashboard that allows users to explore survey patterns, examine model results, and generate predictions.

## 🎯 Project Objectives

- Perform Exploratory Data Analysis (EDA) on a real-world survey dataset.
- Identify and handle missing values and inconsistent categorical data.
- Apply data cleaning and feature engineering techniques.
- Analyse patterns using grouped statistics.
- Develop and evaluate a classification model.
- Build an interactive dashboard using Streamlit.
- Communicate findings through data visualisations and written analysis.

## 📂 Dataset

**Dataset:** Adult Census Income Dataset

**Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/2/adult)

The dataset contains demographic and employment-related information used to investigate whether an individual's annual income exceeds $50,000.

**Dataset Dimensions:**

- Total Records: 32,561
- Total Columns: 15
- Numerical Columns: 6
- Categorical Columns: 9
- Target Variable: `income`

## 🛠️ Technologies & Tools

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook
- Git & GitHub

## 📅 Project Roadmap

### Week 1 – Explore a Survey Dataset

**Completed:**

- Imported Pandas, NumPy, Matplotlib and Seaborn.
- Configured Pandas display settings and Seaborn visualisation theme.
- Defined column names for the headerless Adult Census Income dataset.
- Loaded the dataset using `pd.read_csv()`.
- Verified dataset dimensions using `.shape`.
- Inspected the first five records using `df.head()`.
- Examined column data types, non-null counts and memory usage using `df.info()`.
- Generated numerical descriptive statistics using `df.describe()`.
- Identified categorical columns using `select_dtypes()`.
- Analysed categorical distributions using `value_counts()`.
- Investigated missing values using `isnull().sum()` and identified unknown values represented by `?`.
- Calculated missing-value counts and percentages.
- Created and saved four visualisations using Seaborn and Matplotlib: income distribution, top 10 education categories, age distribution and an education-versus-income heatmap.
- Compared average age and working hours across income categories using `groupby()`.
- Created an education-versus-income frequency table using `pd.crosstab()`.
- Visualised the education and income relationship using a heatmap.
- Documented initial findings and observations.

**Initial Findings:**

- 75.92% of individuals belong to the `<=50K` income category, while 24.08% belong to the `>50K` category.
- `HS-grad` is the most frequently occurring education category.
- The average age is approximately 38.58 years, with a median of 37 years.
- The `workclass`, `occupation`, and `native_country` columns contain unknown values represented by `?`.
- Standard Pandas null-value checks return zero, highlighting the need to investigate non-standard missing-value representations.

**Visualisations:**

#### 1. Income Distribution

![Income Distribution](plots/01_income_distribution.png)

#### 2. Education Distribution

![Education Distribution](plots/02_education_distribution.png)

#### 3. Age Distribution

![Age Distribution](plots/03_age_distribution.png)

#### 4. Education Level vs Income Distribution

![Education Level vs Income Distribution](plots/04_education_income_heatmap.png)

### Week 2 – Clean Responses and Engineer Features

**Completed:**

- Inspected categorical columns and their unique values to identify inconsistent labels.
- Created a reusable `clean_categories(df)` function to remove leading/trailing whitespace, convert categorical text to lowercase and standardise selected country-name variations using a mapping dictionary.
- Verified categorical standardisation and confirmed that the mapped country-name variations no longer remained.
- Replaced non-standard missing-value markers (`?`) with `NaN`.
- Handled missing categorical values by replacing them with `Unknown`.
- Verified that the cleaned dataset contains zero remaining missing values.
- Created an `age_group` feature using `pd.cut()` with five age bands: `17-25`, `26-35`, `36-45`, `46-55` and `56+`.
- Separated the `income` target variable from the input features.
- Converted categorical input features into numerical dummy variables using `pd.get_dummies()` with `drop_first=True`.
- Verified that the encoded feature matrix contains 104 numerical columns, with no remaining non-numeric columns or missing values.
- Compared the original and cleaned datasets, including row counts, column counts, missing values and selected categorical counts.
- Saved the cleaned dataset as `data/processed/survey_clean.csv`.

**Cleaning Summary:**

- Original dataset: 32,561 rows and 15 columns.
- Cleaned dataset: 32,561 rows and 16 columns, including the engineered `age_group` feature.
- Missing values: 4,262 non-standard missing markers (`?`) identified and handled; zero missing values remain after cleaning.
- Encoded feature matrix: 32,561 rows and 104 numerical columns.
- The number of unique categories remained unchanged in the compared columns because the mapped variations did not overlap with existing canonical categories in this dataset.

**Output:**

- Cleaned dataset: `data/processed/survey_clean.csv`
- Data cleaning and feature engineering notebook: `notebooks/02_data_cleaning_feature_engineering.ipynb`

### Week 3 – Analyse Patterns with Grouped Statistics and a Simple Model

**Completed:**

- Compared grouped means and medians for age, education number, weekly working hours, capital gain and capital loss across the `<=50K` and `>50K` income categories.
- Compared income-category proportions across the five engineered age groups using `pd.crosstab()` with row-wise percentages.
- Performed Welch's independent two-sample t-tests (`equal_var=False`) to compare age, education number and weekly working hours between the two income groups.
- Applied a significance threshold of 0.05 and rejected the null hypothesis for all three tested variables.
- Prepared 14 input features by excluding the target variable `income` and the derived `age_group` column.
- Encoded the target variable as 0 for `<=50K` and 1 for `>50K`.
- Split the data into training and testing sets using an 80/20 stratified split and `random_state=42`.
- Identified six numerical features and eight categorical features.
- Built a Scikit-learn preprocessing pipeline using `StandardScaler` for numerical features and `OneHotEncoder(handle_unknown='ignore')` for categorical features.
- Combined preprocessing and `LogisticRegression(max_iter=1000, random_state=42)` in a Scikit-learn `Pipeline`.
- Trained the Logistic Regression model using the training data and generated test-set predictions and class probabilities.
- Evaluated the model using accuracy, precision, recall, F1-score, a classification report and a confusion matrix.
- Documented the model's interpretation and limitations.

**Statistical Analysis Findings:**

- The >50K income group had higher average age (44.25 versus 36.78), education number (11.61 versus 9.60) and weekly working hours (45.47 versus 38.84).
- Welch's t-tests found statistically significant differences in age, education number and weekly working hours between the two income groups at the 0.05 significance level.
- The proportion of individuals in the >50K category increased across age groups up to 46–55, then decreased in the 56+ group.
- Statistical significance indicates evidence of differences between group means; it does not establish causation.

**Model Evaluation Results:**

| Metric           |  Score |
| ---------------- | -----: |
| Accuracy         | 85.60% |
| Precision (>50K) | 73.97% |
| Recall (>50K)    | 61.99% |
| F1-score (>50K)  | 67.45% |

**Confusion Matrix:**

| Actual / Predicted | <=50K | >50K |
| ------------------ | ----: | ---: |
| Actual <=50K       | 4,603 |  342 |
| Actual >50K        |   596 |  972 |

**Confusion Matrix Visualisation:**

![Logistic Regression Confusion Matrix](plots/05_confusion_matrix_education_income.png)

**Model Interpretation:**

- The model identified the <=50K class more effectively, with 93% recall, than the >50K class, with 62% recall.
- It correctly classified 972 actual >50K observations and incorrectly classified 596 actual >50K observations as <=50K.
- The results show reasonable overall classification performance, with scope to improve the identification of the higher-income class.

**Model Limitations:**

- The target classes are imbalanced: approximately 76% of observations belong to the <=50K class and 24% to the >50K class.
- The model misses some actual higher-income cases.
- Logistic Regression may not capture complex non-linear relationships between the input features and income.
- The dataset represents a particular population and historical period, which may limit generalisation to other populations or current income conditions.

**Output:**

- Grouped statistics and Logistic Regression notebook: `notebooks/03_grouped_statistics_and_logistic_regression.ipynb`

### Week 4 – Streamlit Dashboard and Write-up

**Completed:**

- Created the Streamlit application in `app/streamlit_app.py` and configured a wide-layout dashboard.
- Loaded the cleaned survey dataset from `data/processed/survey_clean.csv` and cached it using `st.cache_data`.
- Loaded the saved Logistic Regression preprocessing and classification pipeline from `models/logistic_regression_pipeline.joblib` using `st.cache_resource`.
- Added dataset overview metrics for total records, feature count and both income categories.
- Implemented interactive sidebar filters for workclass, education and sex.
- Added income distribution and income distribution across age groups charts that update according to the selected filters.
- Displayed grouped mean statistics for age, education number, weekly working hours, capital gain and capital loss by income category.
- Implemented CSV export of the currently filtered survey records using `st.download_button()`.
- Displayed the Week 3 Logistic Regression evaluation metrics and the saved confusion matrix visualisation.
- Added a concise explanation of model accuracy, precision, recall, F1-score and the difference in performance between income classes.
- Built an interactive prediction form covering the six numerical and eight categorical model features.
- Integrated the saved pipeline to generate predicted income categories and class probabilities from user inputs.
- Tested the dashboard filters, filtered CSV download and income prediction workflow.
- Added a project disclaimer explaining that predictions are educational estimates based on historical data.

**Dashboard Features:**

- Dataset overview: 32,561 records and 16 columns in the cleaned dataset.
- Interactive filters: workclass, education and sex.
- Dynamic charts: income distribution and income distribution across age groups.
- Grouped statistics: mean values for selected numerical features by income category.
- Model performance: accuracy 85.60%, precision 73.97%, recall 61.99% and F1-score 67.45% for the >50K class.
- Prediction interface: accepts all 14 model input features and displays the predicted income category and estimated class probabilities.
- Data export: downloads the records remaining after the selected filters as a CSV file.

**Output:**

- Streamlit dashboard: `app/streamlit_app.py`
- Saved Logistic Regression pipeline: `models/logistic_regression_pipeline.joblib`
- Confusion matrix visualisation: `plots/05_confusion_matrix_education_income.png`

**Run the Dashboard:**

Install the project dependencies and launch Streamlit from the project root:

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## 📊 Expected Deliverables

- Exploratory Data Analysis notebook.
- Cleaned survey dataset.
- Feature engineering implementation.
- Statistical analysis and classification model.
- Model evaluation report.
- Interactive Streamlit dashboard.
- Project documentation and demonstration video.

## 📈 Project Status

**Current Status:** Weeks 1–4 – Dashboard implementation completed | Demonstration video – Pending

The project includes exploratory data analysis, data cleaning and feature engineering, grouped statistical analysis, Welch's t-tests, Logistic Regression training and evaluation, and an interactive Streamlit dashboard. The dashboard supports categorical filtering, dynamic charts, grouped statistics, filtered CSV downloads and income predictions using the saved model pipeline. The cleaned dataset is saved at `data/processed/survey_clean.csv`, and the trained pipeline is saved at `models/logistic_regression_pipeline.joblib`.

The remaining presentation task is to record the project demonstration video.

## Project Structure

```text
surveylens_public_survey_opinion_data_explorer/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── processed/
│   │   └── survey_clean.csv
│   └── raw/
│       └── adult.data
├── models/
│   └── logistic_regression_pipeline.joblib
├── notebooks/
│   ├── 01_exploratory_data_analysis.ipynb
│   ├── 02_data_cleaning_feature_engineering.ipynb
│   └── 03_grouped_statistics_and_logistic_regression.ipynb
├── plots/
│   ├── 01_income_distribution.png
│   ├── 02_education_distribution.png
│   ├── 03_age_distribution.png
│   ├── 04_education_income_heatmap.png
│   └── 05_confusion_matrix_education_income.png
├── reports/
│   └── figures/
├── src/
│   └── __init__.py
├── README.md
└── requirements.txt
```

## 👨‍💻 Author

**Francis Parwez**

Data Science | Data Analytics | Python | Machine Learning

[GitHub](https://github.com/francisparwez)

---

## Internship

This project was built during the remote [data science internship](https://www.skill-me-intern.in/internships/data-science?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe data science internship](https://img.shields.io/static/v1?label=SkillMe&message=data%20science%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=1376)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=1376
