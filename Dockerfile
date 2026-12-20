FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN bash fetch_data.sh
CMD ["bash", "-c", "python3 argus.py"]
