# Student Performance & Behavior Data Pipeline

**Course:** CSCI461 - Fall 2025  
**Author:** Mohamed [Your Last Name]  
**Dataset:** Student Performance & Behavior Dataset (5,000 records)

---

## Overview
This project implements an end-to-end data pipeline in Docker that analyzes student performance and behavior to extract meaningful insights. The system automatically performs ingestion, preprocessing, analytics, visualization, and clustering.

---

## Pipeline Stages
1. **Ingest** – Loads raw dataset (`ingest.py`)
2. **Preprocess** – Cleans, encodes, and normalizes data (`preprocess.py`)
3. **Analytics** – Generates five insights and correlations (`analytics.py`)
4. **Visualization** – Creates correlation heatmap (`visualize.py`)
5. **Clustering** – Groups students by performance (`cluster.py`)

---

## How to Build & Run

### Build the image
```bash
docker build -t student-pipeline:latest .
