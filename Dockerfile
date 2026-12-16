FROM python:3.14.0-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY configs/ ./configs/
COPY data/ ./data/
COPY run_all.py .

CMD ["python", "run_all.py"]
