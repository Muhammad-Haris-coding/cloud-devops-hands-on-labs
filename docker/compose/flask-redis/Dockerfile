# Use Python 3.12
FROM python:3.12-alpine

# Set working directory
WORKDIR /code

# Flask configuration
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Flask port
EXPOSE 5000

# Start Flask
CMD ["flask", "run", "--debug"]
