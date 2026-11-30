# Start from a small official Python image
FROM python:3.12-slim

# All commands below run inside this folder in the container
WORKDIR /app

# Install libraries first, so Docker can reuse this layer when only code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project files into the container
COPY . .

# Document the port the app listens on
EXPOSE 5000

# Command that runs when the container starts
CMD ["python", "app.py"]