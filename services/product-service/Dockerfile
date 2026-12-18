FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir Flask==3.1.3

COPY services/product-service/app.py .

EXPOSE 5002

CMD ["python", "app.py"]