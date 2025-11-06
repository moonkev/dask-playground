# Use official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements.txt and install dependencies
COPY requirements-k8s.txt ./
RUN pip install --no-cache-dir -r requirements-k8s.txt

# Copy all Python files to the container
COPY dask_app.py ./

EXPOSE 8000

# Default command (can be changed as needed)
CMD ["uvicorn", "dask_app:app", "--host", "0.0.0.0", "--port", "8000"]

