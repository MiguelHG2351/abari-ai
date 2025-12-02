# Contributing to Abari AI

Thank you for your interest in contributing to Abari AI! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/abari-ai.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
5. Install dependencies: `pip install -r requirements.txt`
6. Install development dependencies: `pip install -e .`

## Development Workflow

### 1. Create a Branch

Create a new branch for your feature or bugfix:

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bugfix-name
```

### 2. Make Changes

- Write clean, readable code
- Follow PEP 8 style guidelines
- Add docstrings to functions and classes
- Write tests for new functionality

### 3. Run Tests

Before committing, ensure all tests pass:

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=src --cov-report=html

# View coverage report
# Open htmlcov/index.html in your browser
```

### 4. Code Quality Checks

Run linting and formatting tools:

```bash
# Format code with black
black src tests

# Sort imports with isort
isort src tests

# Check with flake8
flake8 src tests

# Type checking (optional)
mypy src
```

### 5. Pre-commit Hooks (Recommended)

Install pre-commit hooks to automatically check your code:

```bash
pip install pre-commit
pre-commit install
```

This will run checks before each commit.

### 6. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git add .
git commit -m "Add feature: description of your changes"
```

Commit message format:
- `feat: Add new feature`
- `fix: Fix bug in module`
- `docs: Update documentation`
- `test: Add tests for feature`
- `refactor: Refactor code`
- `style: Format code`
- `chore: Update dependencies`

### 7. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub with:
- Clear title and description
- Reference any related issues
- Screenshots (if applicable)

## Code Style

- **Line length**: Maximum 127 characters
- **Formatting**: Use Black for code formatting
- **Imports**: Use isort for import sorting
- **Docstrings**: Use Google-style docstrings

Example:

```python
def calculate_forecast(data: pd.DataFrame, periods: int = 30) -> pd.DataFrame:
    """
    Calculate sales forecast using Prophet model.

    Args:
        data: Historical sales data with 'ds' and 'y' columns
        periods: Number of periods to forecast (default: 30)

    Returns:
        DataFrame containing forecast with predictions and confidence intervals

    Raises:
        ValueError: If data is empty or missing required columns
    """
    # Implementation here
    pass
```

## Testing Guidelines

- Write tests for all new features
- Maintain or improve code coverage
- Use descriptive test names
- Test edge cases and error conditions

Example test:

```python
def test_calculate_forecast_with_valid_data():
    """Test forecast calculation with valid input data"""
    data = pd.DataFrame({
        'ds': pd.date_range('2020-01-01', periods=100),
        'y': range(100)
    })
    
    result = calculate_forecast(data, periods=30)
    
    assert len(result) == 130
    assert 'yhat' in result.columns
```

## Documentation

- Update documentation for new features
- Add docstrings to all public functions
- Update README.md if needed
- Add examples to notebooks

## Pull Request Process

1. Ensure all tests pass
2. Update documentation
3. Add entry to CHANGELOG.md (if applicable)
4. Request review from maintainers
5. Address review comments
6. Wait for approval and merge

## Code Review

All submissions require review. We use GitHub pull requests for this purpose.

Reviewers will check:
- Code quality and style
- Test coverage
- Documentation
- Performance implications
- Security considerations

## Reporting Issues

When reporting issues, please include:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages and stack traces

## Questions?

Feel free to open an issue for questions or discussions.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
