FROM python:3.14-alpine

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN rm -rf venv

EXPOSE 5000

CMD ["python", "app.py"]