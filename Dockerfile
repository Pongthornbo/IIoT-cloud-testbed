FROM python:3.10-slim

WORKDIR /app

# Copy สคริปต์เข้าไป
COPY ems_simulator.py .

# รันสคริปต์
CMD [ "python", "-u", "ems_simulator.py" ]