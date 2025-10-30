#!/usr/bin/env bash
set -e
CONTAINER_NAME=$1
if [ -z "$CONTAINER_NAME" ]; then
echo "Usage: ./summary.sh <container_name_or_id>"
exit 1
fi


# Ensure host results directory exists
mkdir -p customer-analytics/results


# Files to copy (best-effort)
FILES=(/app/pipeline/data_raw.csv /app/pipeline/data_preprocessed.csv /app/pipeline/data_clustered.csv /app/pipeline/insight1.txt /app/pipeline/insight2.txt /app/pipeline/insight3.txt /app/pipeline/summary_plot.png /app/pipeline/clusters.txt)


for f in "${FILES[@]}"; do
docker cp "${CONTAINER_NAME}:${f}" customer-analytics/results/ 2>/dev/null || true
done


# Stop and remove container
docker stop ${CONTAINER_NAME} || true
docker rm ${CONTAINER_NAME} || true


echo "Copied outputs to customer-analytics/results/ and removed container ${CONTAINER_NAME}"