# Use a slim official Python image as the base
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install Python dependencies first (Docker caching trick:
# if requirements.txt hasn't changed, this layer is reused on rebuild)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Tell Docker that this container listens on port 5005
EXPOSE 5005

# Command to run when the container starts
CMD ["python", "app.py"]
