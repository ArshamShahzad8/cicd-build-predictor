# CI/CD Build Failure Prediction - inference image
# Author: Aarsham Shahzad (FA23-BSE-130)
FROM python:3.12-slim

LABEL maintainer="Aarsham Shahzad <FA23-BSE-130>" \
      description="Random Forest inference container for CI/CD build outcome prediction"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MODEL_FILE=/app/model.pkl \
    INPUT_FILE=/input/data/cicd_build_test_data.csv \
    OUTPUT_FILE=/output/predictions.csv

WORKDIR /app

# Install dependencies first so this layer is cached between builds
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the trained model and the inference script
COPY model.pkl inference.py ./

# Folders used for mounted input and output
RUN mkdir -p /input/data /output

ENTRYPOINT ["python", "inference.py"]
