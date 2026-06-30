"""
Sonatype Demo App - Docker Container

Minimal application running in a vulnerable Docker container.
Sonatype Lifecycle will detect policy violations in the container image.

VULNERABILITIES:
- Base image: python:3.9-slim-bullseye (Debian 11 - multiple CVEs)
- requests@2.26.0: CVE-2023-32681, CVE-2024-35195
- flask@2.0.1: CVE-2023-30861
- jinja2@3.0.1: CVE-2024-56201, CVE-2025-27516

GOLDEN VERSIONS:
- Base image: python:3.12-slim-bookworm (Debian 12)
- requests: 2.33.1
- flask: 3.1.3
- jinja2: 3.1.6
"""

from flask import Flask
import requests

app = Flask(__name__)


@app.route('/')
def index():
    return {
        'name': 'Sonatype Demo App - Docker',
        'version': '1.0.0',
        'status': 'Running in vulnerable container',
        'baseImage': 'python:3.9-slim-bullseye',
        'dependencies': {
            'requests': '2.26.0',
            'flask': '2.0.1',
            'jinja2': '3.0.1'
        },
        'vulnerabilities': {
            'baseImage': 'Debian 11 (bullseye) - multiple CVEs',
            'requests': 'CVE-2023-32681 (CVSS 6.1)',
            'flask': 'CVE-2023-30861 (CVSS 7.5)',
            'jinja2': 'CVE-2025-27516 (CVSS 8.8)'
        },
        'nextSteps': [
            'Run Lifecycle container scan to see violations',
            'Review base image CVEs in Lifecycle GUI',
            'Update Dockerfile to use python:3.12-slim-bookworm',
            'Rebuild and verify scan passes'
        ]
    }


@app.route('/health')
def health():
    return {'status': 'healthy'}


if __name__ == '__main__':
    print('=' * 60)
    print('Sonatype Demo App - Docker Container')
    print('=' * 60)
    print('Status: Running in vulnerable container')
    print('Base Image: python:3.9-slim-bullseye (Debian 11)')
    print()
    print('Known Vulnerabilities:')
    print('- Debian 11 (bullseye): Multiple kernel and package CVEs')
    print('- requests@2.26.0: CVE-2023-32681 (CVSS 6.1)')
    print('- flask@2.0.1: CVE-2023-30861 (CVSS 7.5)')
    print('- jinja2@3.0.1: CVE-2025-27516 (CVSS 8.8)')
    print()
    print('Remediation:')
    print('- Update base image to python:3.12-slim-bookworm')
    print('- Update pip packages to golden versions')
    print('=' * 60)

    app.run(host='0.0.0.0', port=5000)
