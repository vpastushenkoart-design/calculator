FROM python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
ENTRYPOINT ["python3", "batch_runner.py"]
