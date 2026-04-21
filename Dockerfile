# Use a lightweight, secure Python base image
FROM python:3.10-slim

# Set the working directory
WORKDIR /app

# Copy your requirements and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all the Tesseract engine files into the container
COPY . .

# Expose the API port
EXPOSE 8000

# Command to run the system intelligence
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
