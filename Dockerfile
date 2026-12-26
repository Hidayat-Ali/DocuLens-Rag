
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

# Install CPU-only PyTorch
RUN pip install --no-cache-dir \
    --default-timeout=300 \
    --retries=10 \
    torch==2.2.2 \
    --index-url https://download.pytorch.org/whl/cpu

# Install remaining dependencies
RUN grep -v '^torch==' requirements.txt > requirements-docker.txt \
    && pip install --no-cache-dir \
       --default-timeout=300 \
       --retries=10 \
       -r requirements-docker.txt

COPY app/ ./app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
