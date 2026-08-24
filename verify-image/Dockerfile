FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir "pyiceberg[s3fs,pyarrow]" pandas

COPY verify_iceberg.py .

CMD ["python", "verify_iceberg.py"]
