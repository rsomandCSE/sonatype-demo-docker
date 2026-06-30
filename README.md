# Sonatype Demo App - Docker Container

Minimal Docker application with intentionally vulnerable base image and dependencies.

## Vulnerabilities

### Base Image
- **python:3.9-slim-bullseye** (Debian 11) - Multiple kernel and package CVEs

### Python Packages
| Package | Version | CVEs | Max CVSS | Golden Version |
|---------|---------|------|----------|----------------|
| requests | 2.26.0 | 4+ | 6.1 | 2.33.1 |
| flask | 2.0.1 | 2+ | 7.5 | 3.1.3 |
| jinja2 | 3.0.1 | 4+ | 8.8 | 3.1.6 |

## Build Instructions

### Prerequisites
- Docker
- Sonatype Lifecycle (IQ Server)
- Container registry (optional)

### Quick Build

```bash
# Build the image
docker build -t sonatype-demo-docker:latest .

# Run the container
docker run -p 5000:5000 sonatype-demo-docker:latest

# Test
curl http://localhost:5000/
```

### Scan with Sonatype Lifecycle

```bash
# Using nexus-iq-cli
nexus-iq-cli \
  -s http://localhost:8070 \
  -a username:password \
  -i sonatype-demo-docker \
  -t build \
  sonatype-demo-docker:latest
```

## Remediation

Update `Dockerfile`:

```dockerfile
FROM python:3.12-slim-bookworm

RUN pip install --no-cache-dir \
    requests==2.33.1 \
    flask==3.1.3 \
    jinja2==3.1.6
```

Then rebuild:

```bash
docker build -t sonatype-demo-docker:latest .
```
