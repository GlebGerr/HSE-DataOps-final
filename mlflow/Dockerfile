FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir --default-timeout=120 mlflow==2.22.0 psycopg2-binary==2.9.9

EXPOSE 5000

CMD ["mlflow", "server", "--host", "0.0.0.0", "--port", "5000"]