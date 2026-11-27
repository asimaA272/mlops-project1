FROM python:3.11-slim
<<<<<<< HEAD
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 5000
=======

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 5000

>>>>>>> 40275ecb3e5cdf1f3379f279fca245d9584f8e4b
CMD ["python", "app.py"]
