FROM python:3.12-slim

WORKDIR /api

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src

CMD ["python", "-m", "fastapi", "run", "./src/app.py", "--host=0.0.0.0"]