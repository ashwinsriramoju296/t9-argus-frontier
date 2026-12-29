FROM python:3.12-slim
WORKDIR /app
COPY day11 /app/day11
# Simulated deployment only. Stdlib only, no pip installs.
RUN python3 day11/d11_fetch.py
CMD ["python3", "-m", "unittest", "discover", "-s", "day11", "-p", "d11_test_*.py"]
