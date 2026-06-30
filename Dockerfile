# Sonatype Demo App - Docker Container
# Base image with known vulnerabilities for demo purposes
FROM python:3.9-slim-bullseye

# Intentionally vulnerable base image - debian bullseye has known CVEs
# Sonatype Lifecycle will detect these and recommend updated base images

LABEL maintainer="Sonatype Demo"
LABEL description="Demo app with intentionally vulnerable base image"
LABEL application-id="sonatype-demo-docker"

# Install vulnerable packages
RUN pip install --no-cache-dir \
    requests==2.26.0 \
    flask==2.0.1 \
    jinja2==3.0.1

# Copy application
COPY app.py /app/app.py

WORKDIR /app

EXPOSE 5000

CMD ["python", "app.py"]
