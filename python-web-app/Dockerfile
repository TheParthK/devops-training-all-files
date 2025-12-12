# Stage 1: Use Ubuntu 22.04 as the base image
FROM ubuntu:22.04

# Set working directory
WORKDIR /app

# Update package manager and install Python and pip
RUN apt-get update && \
    apt-get install -y python3 python3-pip && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

# Copy application files into container
COPY requirements.txt /app/
COPY app.py /app/

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Set environment variable to prevent Python buffering
ENV PYTHONUNBUFFERED=1

# Expose port 5000
EXPOSE 5500

# Set the command to run the Flask app
CMD ["python3", "app.py"]