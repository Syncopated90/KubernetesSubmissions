FROM python:3.16.0a2-slim
WORKDIR /usr/src/app
COPY . .
ENV PYTHONUNBUFFERED=1
RUN pip install nats-py requests
CMD ["python", "broadcaster.py"]