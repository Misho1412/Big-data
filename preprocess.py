#!/usr/bin/env python3
import sys
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import os

# Columns that contain personal information to remove
PII_COLUMNS = ['Student_ID', 'First_Name', 'Last_Name', 'Email' , 'Extracurricular_Activities' ,'Gender_Male','Gender_Female','Quizzes_Avg','Midterm_Score','Assignments_Avg']


def fill_missing(df):
    # Remove PII columns if present
    for c in PII_COLUMNS:
        if c in df.columns:
            df = df.drop(columns=[c])

    # Drop duplicates
    df = df.drop_duplicates()

    # Fill numeric columns with median
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    for c in num_cols:
        df[c] = df[c].fillna(df[c].median())

    # Fill categorical columns with mode
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    for c in cat_cols:
        if not df[c].mode().empty:
            df[c] = df[c].fillna(df[c].mode().iloc[0])
        else:
            df[c] = df[c].fillna('Unknown')

    return df


def encode_and_scale(df):
    df = df.copy()

    # Map ordered categories
    if 'Parent_Education_Level' in df.columns:
        edu_map = {'None': 0, 'High School': 1, "Bachelor's": 2, "Master's": 3, 'PhD': 4}
        df['Parent_Education_Level_ord'] = df['Parent_Education_Level'].map(edu_map).fillna(0)

    if 'Family_Income_Level' in df.columns:
        income_map = {'Low': 0, 'Medium': 1, 'High': 2}
        df['Family_Income_Level_ord'] = df['Family_Income_Level'].map(income_map).fillna(1)

    # Simple binary encodings
    for col in ['Extracurricular_Activities', 'Internet_Access_at_Home']:
        if col in df.columns:
            df[col + '_bin'] = df[col].map({'Yes': 1, 'No': 0}).fillna(0)

    # Gender one-hot encoding
    if 'Gender' in df.columns:
        g = pd.get_dummies(df['Gender'], prefix='Gender')
        df = pd.concat([df, g], axis=1)

    # Grade numeric mapping
    if 'Grade' in df.columns:
        grade_map = {'A': 4, 'B': 3, 'C': 2, 'D': 1, 'F': 0}
        df['Grade_num'] = df['Grade'].map(grade_map).fillna(0)

    return df


def reduce_and_discretize(df):
    df = df.copy()

    # Discretize Sleep_Hours_per_Night
    if 'Sleep_Hours_per_Night' in df.columns:
        df['Sleep_bin'] = pd.cut(
            df['Sleep_Hours_per_Night'],
            bins=[0, 5, 7, 9, 24],
            labels=['VeryLow', 'Low', 'Good', 'High']
        )
        df['Sleep_bin_ord'] = df['Sleep_bin'].map(
            {'VeryLow': 0, 'Low': 1, 'Good': 2, 'High': 3}
        ).fillna(1)

    # Select numeric features for PCA
    numeric_features = [
        'Attendance (%)', 'Final_Score', 'Participation_Score','Total_Score', 'Study_Hours_per_Week'
    ]
    available_nums = [c for c in numeric_features if c in df.columns]

    if len(available_nums) >= 3:
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(df[available_nums])
        pca = PCA(n_components=min(5, X_scaled.shape[1]))
        pcs = pca.fit_transform(X_scaled)
        for i in range(pcs.shape[1]):
            df[f'PC{i + 1}'] = pcs[:, i]

    return df


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else 'data_raw.csv'
    print(f"[preprocess] Loading {input_path}")
    df = pd.read_csv(input_path)

    df = fill_missing(df)
    df = encode_and_scale(df)
    df = reduce_and_discretize(df)

    # Save cleaned data
    df.to_csv('data_preprocessed.csv', index=False)
    print('[preprocess] Saved data_preprocessed.csv')

    # Automatically continue the pipeline
    os.system('python analytics.py data_preprocessed.csv')


if __name__ == '__main__':
    main()
