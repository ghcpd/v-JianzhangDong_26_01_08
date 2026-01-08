FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV DATABASE_URL=sqlite:///my_database.db
ENV SECRET_KEY=docker-default-key
ENV FLASK_APP=app.py

EXPOSE 5000

CMD ["python", "app.py"]
