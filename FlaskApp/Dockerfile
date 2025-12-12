# 1. Start with Python 3.9 image
FROM python:3.9-slim

# 2. Add metadata
LABEL maintainer="parthkalia@example.com"
LABEL description="A simple Flask web application"
LABEL version="1.0"

# 3. Set environment variables
ENV PYTHONUNBUFFERED=1
ENV APP_NAME="FlaskApp"
ENV PORT=5000

# 4. Set working directory inside container
WORKDIR /app

# 5. Copy requirements file
COPY requirements.txt .

# 6. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 7. Copy application files
COPY app.py .
COPY templates/ ./templates/

# 8. Create a non-root user (security best practice)
RUN useradd -m appuser
USER appuser

# 9. Expose the port
EXPOSE 5000

# 10. Run the application
CMD ["python", "app.py"]