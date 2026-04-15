FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY . .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    django>=6.0.4 \
    djangorestframework \
    djoser \
    djangorestframework-simplejwt \
    psycopg2-binary \
    python-dotenv \
    drf-spectacular

EXPOSE 8000

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

