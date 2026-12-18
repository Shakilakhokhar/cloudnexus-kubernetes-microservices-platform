FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir Flask==3.1.3 requests

COPY services/order-services/app.py .

EXPOSE 5003

CMD ["python", "app.py"]
