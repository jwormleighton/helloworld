# helloworld

A minimal Hello World Python package demonstrating modern project layout and tooling.

## Prerequisites

- Python 3.11 or newer

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Usage

```bash
python -m helloworld
helloworld
helloworld --name Alice
```

## Development

Run tests:

```bash
pytest
```

Lint and format:

```bash
ruff check .
ruff format --check .
```

Auto-format:

```bash
ruff format .
```

## License

MIT
