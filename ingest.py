#!/usr/bin/env python3
import sys
import pandas as pd
import os

def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else 'student_data.csv'
    print(f"[ingest] Loading dataset from: {input_path}")
    df = pd.read_csv(input_path)
    df.to_csv('data_raw.csv', index=False)
    print('[ingest] Saved data_raw.csv')

    # call next script in pipeline
    os.system('python preprocess.py data_raw.csv')

if __name__ == '__main__':
    main()
