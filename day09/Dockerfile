FROM python:3.12-slim
WORKDIR /app
COPY day09 /app/day09
# Simulated deployment only. Stdlib only, no pip installs.
RUN python3 day09/d09_fetch.py
CMD ["python3", "-m", "unittest", "discover", "-s", "day09", "-p", "d09_test_*.py"]
