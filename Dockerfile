# Use an official Python image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy requirements into the container
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

# Expose the application port
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
