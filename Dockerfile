FROM python:3.12-slim

# Required for OpenCV and other ML libraries
RUN apt-get update && apt-get install -y \
    build-essential \
    libgl1-mesa-glx \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements first for faster builds
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all files (Ensure Yoga Data.xlsx is in your GitHub root)
COPY . .

# IMPORTANT: Cloud Run injects a PORT environment variable (usually 8080)
# This command tells Streamlit to listen specifically on that port
CMD streamlit run app.py --server.port=${PORT:-8080} --server.address=0.0.0.0