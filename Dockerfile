# Gunakan image Python ringan
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy file dependency
COPY requirements.txt .

# Install dependency
RUN pip install --no-cache-dir -r requirements.txt

# Copy semua file project
COPY . .

# Expose port untuk FastAPI
EXPOSE 8000

# Jalankan FastAPI dengan Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
