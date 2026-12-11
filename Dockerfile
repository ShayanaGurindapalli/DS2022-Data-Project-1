FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY penguins.py conftest.py ./
COPY data/ data/
COPY tests/ tests/

CMD ["python", "penguins.py"]x
