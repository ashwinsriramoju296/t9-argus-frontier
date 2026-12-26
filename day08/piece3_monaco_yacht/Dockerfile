FROM python:3.12-slim
LABEL piece="YARDMARGIN" label="simulated deployment"
WORKDIR /app
COPY common /app/common
COPY piece3_monaco_yacht /app/piece3_monaco_yacht
WORKDIR /app/piece3_monaco_yacht
CMD ["python", "watch.py"]
