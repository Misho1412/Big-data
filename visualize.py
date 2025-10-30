#!/usr/bin/env python3
import sys
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

sns.set_theme()


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else 'data_preprocessed.csv'
    df = pd.read_csv(input_path)

    # Create a correlation heatmap for numeric columns
    numeric = df.select_dtypes(include=['number'])
    if numeric.shape[1] >= 2:
        corr = numeric.corr()
        plt.figure(figsize=(10, 8))
        sns.heatmap(corr, annot=True, fmt='.2f', square=True)
        plt.title('Correlation heatmap (numeric features)')
        plt.tight_layout()
        plt.savefig('summary_plot.png')
        print('[visualize] Saved summary_plot.png')
    else:
        # Fallback: histogram of Total_Score
        if 'Total_Score' in df.columns:
            plt.figure(figsize=(8, 5))
            plt.hist(df['Total_Score'].dropna(), bins=20)
            plt.xlabel('Total_Score')
            plt.ylabel('Count')
            plt.title('Distribution of Total_Score')
            plt.tight_layout()
            plt.savefig('summary_plot.png')
            print('[visualize] Saved summary_plot.png (histogram)')
        else:
            print('[visualize] Not enough numeric data to plot')

    # Continue pipeline
    os.system('python cluster.py data_preprocessed.csv')


if __name__ == '__main__':
    main()
