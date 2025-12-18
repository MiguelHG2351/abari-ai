# Abari AI - ML Project

![CI](https://github.com/MiguelHG2351/abari-ai/workflows/CI/badge.svg)
![Lint](https://github.com/MiguelHG2351/abari-ai/workflows/Lint/badge.svg)
![Docker](https://github.com/MiguelHG2351/abari-ai/workflows/Docker/badge.svg)

Proyecto de *Machine Learning* para pronóstico de ventas usando Prophet y otras técnicas de ML.

## Estructura del proyecto

```text
ml-project/
├── src/                    # Código fuente del proyecto (funciones, librerías, flujos de trabajo)
├── tests/                  # Pruebas unitarias (pytest) para las diferentes funciones
├── notebooks/              # Directorio para almacenar notebooks
├── data/                   # Datos del proyecto para pruebas locales o salidas (no se rastrea con control de versiones)
├── docs/                   # Documentación del proyecto
├── README.md               # README del proyecto
├── requirements.txt        # Archivo de requisitos por defecto de Python
├── setup.py                # Archivo de configuración del paquete Python
└── LICENSE                 # Archivo de licencia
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
