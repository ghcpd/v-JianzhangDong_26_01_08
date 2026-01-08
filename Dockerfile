FROM python:3.11-slim

WORKDIR /app

# install runtime deps
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy app
COPY . /app

# non-root user
RUN useradd --create-home appuser || true
USER appuser

ENV FLASK_APP=app:create_app()
ENV FLASK_ENV=production
EXPOSE 5000

# run with gunicorn using the factory
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:create_app()"]
