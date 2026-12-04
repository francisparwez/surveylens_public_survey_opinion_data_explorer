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
- Verified the dataset dimensions using `.shape`.

**Upcoming:**

- Examine data types and descriptive statistics.
- Analyse categorical variables using `value_counts()` and `groupby()`.
- Identify missing values.
- Create summary tables and bar charts.
- Document initial findings.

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

**Current Status:** Week 1 – Explore a Survey Dataset (Dataset Loading Completed)

The dataset has been successfully loaded and its dimensions verified. Exploratory inspection, statistical analysis and visualisation are the next tasks.

This repository will be updated progressively as each internship milestone is completed.

## Project Structure

```
surveylens_public_survey_opinion_data_explorer/
├── app
├── data
│   ├── processed
│   └── raw
│       └── adult.data
├── models
├── notebooks
│   └── 01_exploratory_data_analysis.ipynb
├── reports
│   └── figures
├── src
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
