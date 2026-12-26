FROM python:3.12-slim
LABEL piece="SEAWATCH" label="simulated deployment"
WORKDIR /app
COPY common /app/common
COPY piece2_bahrain_offshore /app/piece2_bahrain_offshore
WORKDIR /app/piece2_bahrain_offshore
CMD ["python", "watch.py"]
