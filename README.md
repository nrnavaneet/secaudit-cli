# Security Audit CLI

A comprehensive command-line tool for security auditing, vulnerability scanning, and compliance checking of codebases and infrastructure.

## Features

- **Vulnerability Scanning**: Detect security vulnerabilities in dependencies, code patterns, and configurations
- **Secret Detection**: Identify hardcoded secrets, API keys, and credentials
- **Dependency Analysis**: Scan package dependencies for known vulnerabilities
- **Configuration Auditing**: Check security configurations in various file formats
- **Compliance Checking**: Validate against security standards (OWASP, CIS, etc.)
- **Multi-format Support**: Parse and analyze JSON, YAML, TOML, XML, Dockerfiles, Kubernetes manifests
- **Custom Rules**: Define and apply custom security rules
- **Report Generation**: Generate detailed reports in multiple formats (JSON, HTML, Markdown, CSV)

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Scan a directory for vulnerabilities
secaudit scan /path/to/project

# Scan with specific scanners
secaudit scan --scanners vulnerability,secret,dependency /path/to/project

# Generate HTML report
secaudit scan --output report.html --format html /path/to/project

# Check compliance
secaudit compliance --standard owasp /path/to/project

# Scan Docker images
secaudit docker scan image:tag

# Continuous monitoring
secaudit monitor --watch /path/to/project
```

## Architecture

- **Core**: Core scanning engine and orchestration
- **Scanners**: Individual scanner implementations (vulnerability, secret, dependency, config)
- **Parsers**: File format parsers (JSON, YAML, Dockerfile, K8s, etc.)
- **Reporters**: Report generation and formatting
- **Commands**: CLI command implementations
- **Utils**: Utility functions and helpers
- **Models**: Data models and schemas

## Requirements

- Python 3.8+
- See requirements.txt for dependencies

## License

MIT

