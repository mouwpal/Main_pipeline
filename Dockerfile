FROM python:3.12-slim
RUN pip install pytest
WORKDIR /app
COPY . .
CMD ["python", "app.py"]
