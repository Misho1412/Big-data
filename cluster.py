#!/usr/bin/env python3
import sys
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else 'data_preprocessed.csv'
    df = pd.read_csv(input_path)

    features = [
        'Study_Hours_per_Week', 'Attendance (%)', 'Assignments_Avg', 'Quizzes_Avg',
        'Participation_Score', 'Projects_Score', 'Total_Score'
    ]
    available = [c for c in features if c in df.columns]

    if len(available) < 2:
        print('[cluster] Not enough numeric features for clustering')
        return

    X = df[available].fillna(df[available].median())
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)

    # Define number of clusters (k=3)
    k = 3
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(Xs)

    df['Cluster'] = labels
    counts = df['Cluster'].value_counts().sort_index()

    with open('clusters.txt', 'w') as f:
        f.write('Cluster summary:\n')
        for idx, cnt in counts.items():
            f.write(f"Cluster {idx}: {cnt} students\n")

        f.write('\nCluster centers (scaled values):\n')
        centers = pd.DataFrame(kmeans.cluster_centers_, columns=available)
        f.write(centers.to_string(index=True))

    df.to_csv('data_clustered.csv', index=False)
    print('[cluster] Wrote clusters.txt and data_clustered.csv')


if __name__ == '__main__':
    main()
