FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && pip install -r requirements.txt
# default command runs tests
CMD ["/bin/sh", "-c", "./run_test.sh"]