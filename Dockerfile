FROM python:3.9 AS backend-builder
WORKDIR /reservation
COPY . .
RUN pip install --no-cache-dir -r requirements.txt

