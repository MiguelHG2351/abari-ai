# Getting Started

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

- `src/`: Source code for the project
- `tests/`: Unit tests
- `notebooks/`: Jupyter notebooks for exploration and analysis
- `data/`: Data files (not tracked in git)
- `docs/`: Documentation

## Running Tests

```bash
pytest tests/
```

## Development

Install the package in development mode:

```bash
pip install -e .
```
