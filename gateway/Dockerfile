FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir Flask==3.1.3 requests

COPY gateway/app.py ./gateway/app.py
COPY frontend ./frontend

WORKDIR /app/gateway

EXPOSE 5000

CMD ["python", "app.py"]