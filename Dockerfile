FROM python:3.12-slim

WORKDIR /app

COPY index.html web_server.py ./

ENV PYTHONUNBUFFERED=1
EXPOSE 8080

CMD ["python", "web_server.py"]
