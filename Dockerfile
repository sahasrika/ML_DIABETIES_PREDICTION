FROM python:3.11-slim

WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY BACKEND/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY BACKEND/app.py .
COPY BACKEND/train_model.py .
COPY BACKEND/model ./model
COPY BACKEND/static ./static
COPY BACKEND/templates ./templates

# Train the model during build
RUN python train_model.py

# Expose the port the app runs on
EXPOSE 5000

# Command to run the application
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]