import pandas as pd
from sklearn.impute import SimpleImputer
import numpy as np
data = pd.read_csv("/home/shoaib/python/student_success/data/student-success.csv")
df = pd.DataFrame(data)
print(df.head())
print(df.shape)
missing_sleep_hours=df["sleep_hours"].isnull().sum()/1215  * 100
missing_prior_gpa=df["prior_gpa"].isnull().sum()/1215 * 100
missing_commute_minutes = df["commute_minutes"].isnull().sum()/1215 * 100
print(missing_sleep_hours)
print(missing_commute_minutes)
print(missing_prior_gpa)
imputer =SimpleImputer(strategy="median")
df_filled = imputer.fit_transform(df[["commute_minutes",'prior_gpa','sleep_hours']])
print(df_filled)
df[['commute_minutes','prior_gpa','sleep_hours']]=df_filled
df_duplicate=df[df['student_id'].duplicated(keep=False)]
print(df_duplicate)
clean_df = df.drop_duplicates(keep='first')
print(clean_df.shape)
print(clean_df.info())
print(clean_df.head())
clean_df['major']=clean_df['major'].str.lower().str.strip()
major_mapping={
    "ds":"data science",
    "econ":"economics",
    "math":"mathematics",
    'stat':"statistics",
    'comp sci':"computer science",
    "cs":"computer science",
    "bio":"biology",
    "data sci":"data science",
    "stats":"statistics"
}
clean_df["major"]=clean_df["major"].replace(major_mapping)
print(clean_df['major'].unique())
print(clean_df["major"].value_counts())
clean_df["passed"]=clean_df["passed"].str.lower()
pass_mapping={
    'true':'yes',
    'false':"no",
    'y':"yes",
    '1':'yes',
    'n':'no',
    '0':'no'
}
clean_df["passed"]=clean_df["passed"].replace(pass_mapping)
print(clean_df['passed'].unique())
print(clean_df["passed"].value_counts())
print(clean_df['class_year'].unique())
print(clean_df['part_time_job'].unique())
clean_df['age'] = clean_df['age'].where(clean_df['age'] <= 100, np.nan)
clean_df['study_hours_week'] = clean_df['study_hours_week'].where(clean_df['study_hours_week'] >= 0, np.nan)
clean_df['attendance_pct'] = clean_df['attendance_pct'].where(clean_df['attendance_pct'] <= 100, np.nan)
filled_df = imputer.fit_transform(clean_df[['age','study_hours_week','attendance_pct']])
clean_df[['age','study_hours_week','attendance_pct']]=filled_df
print(clean_df[['age', 'study_hours_week', 'attendance_pct']].isnull().sum())
print(clean_df.describe())
clean_df.to_csv('cleaned-student.csv',index=False)