FROM python:3.12-slim
WORKDIR /app
COPY appl.py .
ENV APP_VERSION=1.0
CMD ["python3", "appl.py"]
