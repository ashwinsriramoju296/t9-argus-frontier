FROM python:3.12-slim
LABEL piece="WATERSURGE" label="simulated deployment"
WORKDIR /app
COPY common /app/common
COPY piece1_kuwait_water /app/piece1_kuwait_water
WORKDIR /app/piece1_kuwait_water
CMD ["python", "watch.py"]
