FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY common common
COPY lab_a lab_a
COPY data data
EXPOSE 8000
CMD ["uvicorn", "lab_a.app:app", "--host", "0.0.0.0", "--port", "8000"]
