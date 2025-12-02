# CI/CD Documentation

## Overview

This project uses GitHub Actions for continuous integration and continuous deployment (CI/CD).

## Workflows

### 1. CI Workflow (`ci.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop` branches

**Jobs:**
- **Test**: Runs tests on multiple Python versions (3.9, 3.10, 3.11)
  - Installs dependencies
  - Runs linting with flake8
  - Runs tests with pytest
  - Generates coverage reports
  - Uploads coverage to Codecov

### 2. Lint Workflow (`lint.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop` branches

**Jobs:**
- **Lint**: Checks code quality
  - Code formatting with Black
  - Import sorting with isort
  - Linting with flake8
  - Static analysis with pylint

### 3. Deploy Workflow (`deploy.yml`)

**Triggers:**
- Push tags matching `v*` (e.g., v1.0.0)

**Jobs:**
- **Deploy**: Builds and publishes package
  - Builds Python package
  - Checks package with twine
  - (Optional) Publishes to PyPI

### 4. Docker Workflow (`docker.yml`)

**Triggers:**
- Push to `main` branch
- Push tags matching `v*`
- Pull requests to `main` branch

**Jobs:**
- **Build**: Builds and pushes Docker image
  - Builds Docker image
  - Pushes to Docker Hub (on main/tags)
  - Uses layer caching for faster builds

## Setup Requirements

### GitHub Secrets

Add these secrets to your GitHub repository:

1. **For PyPI deployment:**
   - `PYPI_API_TOKEN`: PyPI API token for package publishing

2. **For Docker deployment:**
   - `DOCKER_USERNAME`: Docker Hub username
   - `DOCKER_PASSWORD`: Docker Hub password or access token

3. **For Codecov (optional):**
   - `CODECOV_TOKEN`: Codecov token for coverage reports

### Dependabot

Dependabot is configured to automatically update:
- GitHub Actions versions (weekly)
- Python dependencies (weekly)
- Docker base images (weekly)

## Local Development

### Pre-commit Hooks

Install pre-commit hooks for local development:

```bash
pip install pre-commit
pre-commit install
```

This will run checks before each commit:
- Code formatting (Black)
- Import sorting (isort)
- Linting (flake8)
- Type checking (mypy)

### Running Tests Locally

```bash
# Install test dependencies
pip install pytest pytest-cov flake8 black isort pylint

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest tests/ -v --cov=src --cov-report=html

# Run linting
flake8 src tests
black --check src tests
isort --check-only src tests
```

### Building Docker Image Locally

```bash
# Build image
docker build -t abari-ai:latest .

# Run container
docker run -p 8000:8000 abari-ai:latest
```

## Release Process

1. Update version in `setup.py` and `src/__init__.py`
2. Commit changes: `git commit -m "Bump version to X.Y.Z"`
3. Create and push tag: `git tag vX.Y.Z && git push origin vX.Y.Z`
4. GitHub Actions will automatically:
   - Run all tests
   - Build the package
   - Build Docker image
   - (Optional) Publish to PyPI

## Status Badges

Add these badges to your README.md:

```markdown
![CI](https://github.com/MiguelHG2351/abari-ai/workflows/CI/badge.svg)
![Lint](https://github.com/MiguelHG2351/abari-ai/workflows/Lint/badge.svg)
![Docker](https://github.com/MiguelHG2351/abari-ai/workflows/Docker/badge.svg)
[![codecov](https://codecov.io/gh/MiguelHG2351/abari-ai/branch/main/graph/badge.svg)](https://codecov.io/gh/MiguelHG2351/abari-ai)
```
