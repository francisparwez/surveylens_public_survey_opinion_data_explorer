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
- Created and saved three visualisations using Seaborn and Matplotlib: income distribution, top 10 education categories and age distribution.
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

- Standardise inconsistent categorical values.
- Handle missing values using a documented strategy.
- Create meaningful grouped or bucketed features.
- Convert categorical variables using `pandas.get_dummies()`.
- Compare the dataset before and after cleaning.

### Week 3 – Analyse Patterns with Grouped Statistics and a Simple Model

- Compare grouped means and medians.
- Perform statistical comparisons.
- Prepare training and testing datasets.
- Train a Logistic Regression classifier.
- Evaluate model performance using classification metrics and a confusion matrix.
- Interpret model strengths and limitations.

### Week 4 – Streamlit Dashboard and Write-up

- Develop an interactive Streamlit dashboard.
- Add filters for categorical variables.
- Display dynamically updated charts and grouped statistics.
- Integrate the trained classification model.
- Implement interactive predictions.
- Document the project and record a demonstration.

## 📊 Expected Deliverables

- Exploratory Data Analysis notebook.
- Cleaned survey dataset.
- Feature engineering implementation.
- Statistical analysis and classification model.
- Model evaluation report.
- Interactive Streamlit dashboard.
- Project documentation and demonstration video.

## 📈 Project Status

**Current Status:** Week 1 – Explore a Survey Dataset (Completed)

Dataset loading, initial inspection, categorical analysis, missing-value investigation, four visualisations, grouped statistical comparisons, education-versus-income analysis and initial findings have been completed.

This repository will be updated progressively as each internship milestone is completed.

## Project Structure

```text
surveylens_public_survey_opinion_data_explorer/
├── app/
├── data/
│   ├── processed/
│   └── raw/
│       └── adult.data
├── models/
├── notebooks/
│   └── 01_exploratory_data_analysis.ipynb
├── plots/
│   ├── 01_income_distribution.png
│   ├── 02_education_distribution.png
│   ├── 03_age_distribution.png
│   └── 04_education_income_heatmap.png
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

_Developed as part of the SkillMe Four-Week Remote Data Science Internship._
