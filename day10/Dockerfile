FROM python:3.12-slim
WORKDIR /app
COPY day10 /app/day10
# Simulated deployment only. Stdlib only, no pip installs.
RUN python3 day10/d10_fetch.py
CMD ["python3", "-m", "unittest", "discover", "-s", "day10", "-p", "d10_test_*.py"]
