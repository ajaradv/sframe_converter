FROM --platform=linux/amd64 python:3.8-slim

# Install old pip & dependencies
RUN pip install --no-cache-dir pip==23.2.1 setuptools wheel \
 && pip install --no-cache-dir turicreate==6.4.1

WORKDIR /app
COPY convert.py /app/convert.py
