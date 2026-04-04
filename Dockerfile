FROM python:3.12-slim

WORKDIR /app

# Install updated system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your Yoga_Buddy files
COPY . .

# Set the port for Cloud Run
EXPOSE 8080

# Use the shell form to ensure the $PORT variable is used
CMD streamlit run app.py --server.port=${PORT:-8080} --server.address=0.0.0.0