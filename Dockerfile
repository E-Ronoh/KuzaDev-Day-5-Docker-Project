# Start with a lightweight Python image
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the dependencies file
COPY requirements.txt .

# Install the required Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the Flask application into the container
COPY app.py .

# Document the port used by Flask
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
