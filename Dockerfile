FROM python:3.12-slim

WORKDIR /app


# Step 3: Install only what is strictly necessary
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*



# Copy only requirements first to leverage Docker cache
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Cloud Run defaults to 8080. Streamlit must match this.
EXPOSE 8080

# Use the shell form of CMD to allow environment variable expansion
# This ensures Streamlit listens on the port GCP provides
CMD streamlit run app.py --server.port=8080 --server.address=0.0.0.0