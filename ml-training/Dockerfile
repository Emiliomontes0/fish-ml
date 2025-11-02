# Use TensorFlow GPU base image for better performance
FROM tensorflow/tensorflow:2.15.0-gpu

# Install system dependencies
RUN apt-get update && apt-get install -y \
    python3-pip \
    git \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .

# Upgrade pip and install Python dependencies
RUN pip3 install --no-cache-dir --upgrade pip && \
    pip3 install --no-cache-dir -r requirements.txt

# Copy the entire ml-training directory
COPY . .

# Create necessary directories
RUN mkdir -p data/raw data/processed models

# Expose any ports if needed (for future API)
EXPOSE 8000

# Default command (can be overridden)
CMD ["python3", "train.py"]

