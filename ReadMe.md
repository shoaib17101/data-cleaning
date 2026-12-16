# Student Data Cleaning and Preprocessing

A beginner-friendly data cleaning project using Python, Pandas, NumPy, and Scikit-learn. The goal was to identify and fix common data quality issues in a student dataset and prepare it for further analysis and machine learning.

## Project Overview

The original dataset contained student information such as major, class year, age, weekly study hours, sleep hours, attendance, GPA, and exam scores.

Before analysis or model training, the dataset needed cleaning and preprocessing to improve its consistency and reliability.

## Tools & Libraries

- Python
- Pandas
- NumPy
- Scikit-learn

## Dataset Information

| Description | Details |
|---|---|
| Original records | 1,215 |
| Final records | 1,200 |
| Columns | 13 |
| Duplicate records removed | 15 |
| Missing values | Handled |
| Invalid numerical values | Identified and corrected |

## Data Cleaning Process

### 1. Handling Missing Values

Identified missing values in:

- `sleep_hours`
- `prior_gpa`
- `commute_minutes`

Used Scikit-learn's `SimpleImputer` with the median strategy to fill missing numerical values.

### 2. Removing Duplicate Records

- Identified duplicate student IDs.
- Found 15 duplicate records.
- Removed duplicates while retaining the first occurrence of each record.

### 3. Standardizing Categorical Data

Cleaned inconsistent values in the `major` column, including differences in capitalization, whitespace, and abbreviations.

Standardized the `passed` column by converting different representations such as `TRUE`, `Y`, `1`, and `No` into consistent `yes` and `no` values.

### 4. Handling Invalid Numerical Values

Identified and handled invalid values in:

- `age`: Values above 100.
- `study_hours_week`: Negative values.
- `attendance_pct`: Values above 100%.

Replaced invalid values with `NaN` and used median imputation to fill them.

## Final Dataset Validation

After cleaning, the dataset contained:

- 1,200 records.
- 13 columns.
- No missing values.
- No duplicate records.
- Standardized categorical values.
- Corrected invalid numerical values.

## Project Structure

```text
student-data-cleaning/
│
├── data/
│   └── student-success-cleaned.csv
│
├── notebooks/
│   └── data-cleaning.py
│
└── README.md
```

## What I Learned

Through this project, I gained practical experience with:

- Inspecting datasets using Pandas.
- Identifying and handling missing values.
- Removing duplicate records.
- Cleaning and standardizing categorical data.
- Detecting invalid numerical values.
- Applying median imputation using Scikit-learn.
- Validating cleaned datasets.

## Future Improvements

- Perform Exploratory Data Analysis (EDA).
- Visualize relationships between student performance and other variables.
- Explore machine learning models for student performance prediction.

---

**Author:** Shoaib Khan

**Project Type:** Data Cleaning and Preprocessing

**Status:** Completed