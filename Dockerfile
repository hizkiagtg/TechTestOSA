FROM python:3.11-slim

WORKDIR /app

# Copy requirements first (important for Docker caching)
COPY app/requirements.txt /app/requirements.txt

# Install deps
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r /app/requirements.txt

# Copy source code AFTER installing deps
COPY app/ /app/

EXPOSE 8000

# Use Python -m to ensure uvicorn is in path
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
