# Run with docker run -v "$(pwd):/app" <image-name>

FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir numpy matplotlib

COPY heat_2d.py .

CMD ["python", "heat_2d.py"]