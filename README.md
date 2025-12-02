# Abari AI - ML Project

![CI](https://github.com/MiguelHG2351/abari-ai/workflows/CI/badge.svg)
![Lint](https://github.com/MiguelHG2351/abari-ai/workflows/Lint/badge.svg)
![Docker](https://github.com/MiguelHG2351/abari-ai/workflows/Docker/badge.svg)

Machine Learning project for sales forecasting using Prophet and other ML techniques.

## Project Structure

```
ml-project/
├── src/                    # Project source code (functions, libs, workflows)
├── tests/                  # Unit tests (pytest) for the different functions
├── notebooks/              # Directory for storing notebooks
├── data/                   # Project data for local tests or outputs (not tracked by version control)
├── docs/                   # Project documentation
├── README.md              # Project README
├── requirements.txt       # Default Python requirements file
├── setup.py               # Python package setup file
└── LICENSE                # License file
```

## Installation

```bash
pip install -r requirements.txt
```

## Development

Install in development mode:

```bash
pip install -e .
```

## Testing

Run tests with pytest:

```bash
pytest tests/
```

## Usage

See the notebooks directory for example usage and analysis.

## CI/CD

This project uses GitHub Actions for continuous integration and deployment:

- **CI**: Automated testing on multiple Python versions
- **Lint**: Code quality checks with flake8, black, isort, and pylint
- **Docker**: Automated Docker image builds
- **Deploy**: Package deployment to PyPI (on version tags)

See [CI/CD Documentation](docs/ci_cd.md) for more details.

## Docker

Build and run with Docker:

```bash
docker build -t abari-ai .
docker run -p 8000:8000 abari-ai
```

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.
