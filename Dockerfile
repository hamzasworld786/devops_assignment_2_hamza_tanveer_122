# Base image
FROM python:3.11-slim

# Working directory inside the container
WORKDIR /app

# Install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Expose the port the Flask app listens on
EXPOSE 5000

# Run the web app
CMD ["python", "-u", "app.py"]