# TestHellos

**A lightweight collection of reusable Python utilities for everyday development.**

TestHellos is a Python package designed to provide simple, reusable helper functions for mathematical operations and string manipulation.

Whether you're building a small script or a larger Python application, TestHellos helps you avoid rewriting common utility functions.

---

## Features

- Simple mathematical operations.
- String reversal.
- Word counting.
- Word capitalization.
- Lightweight and easy to use.
- No external runtime dependencies.
- Easy integration into Python projects.

---

## Installation

Install TestHellos using pip:

```bash
pip install testhellos
```

---

## Quick Start

```python
from testhellos import add, subtract, multiply, divide
from testhellos import reverse_string, count_words, capitalize_words

# Mathematical operations
print(add(10, 20))          # 30
print(subtract(20, 10))     # 10
print(multiply(5, 5))       # 25
print(divide(20, 4))        # 5.0

# String operations
print(reverse_string("Python"))        # nohtyP
print(count_words("Hello Python"))     # 2
print(capitalize_words("hello world")) # Hello World
```

---

## Available Functions

### Mathematical Utilities

```python
from testhellos import add, subtract, multiply, divide
```

| Function | Description |
|---|---|
| `add(a, b)` | Adds two numbers |
| `subtract(a, b)` | Subtracts two numbers |
| `multiply(a, b)` | Multiplies two numbers |
| `divide(a, b)` | Divides two numbers |

Example:

```python
print(add(10, 5))       # 15
print(subtract(10, 5))  # 5
print(multiply(10, 5))  # 50
print(divide(10, 5))    # 2.0
```

Note: `divide()` raises a `ValueError` when the divisor is zero.

### String Utilities

```python
from testhellos import reverse_string, count_words, capitalize_words
```

| Function | Description |
|---|---|
| `reverse_string(text)` | Reverses a string |
| `count_words(text)` | Counts words in a string |
| `capitalize_words(text)` | Capitalizes each word |

Example:

```python
print(reverse_string("Hello"))          # olleH
print(count_words("Python is awesome")) # 3
print(capitalize_words("hello world"))  # Hello World
```

---

## Project Structure

```text
testhellos/
│
├── dist/
│   ├── testhellos-0.1.0-py3-none-any.whl
│   └── testhellos-0.1.0.tar.gz
│
├── src/
│   └── testhellos/
│       ├── __init__.py
│       ├── math_utils.py
│       └── string_utils.py
│
├── tests/
│   └── test_math_utils.py
│
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## Development Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/testhellos.git
cd testhellos
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

**Linux / macOS**

```bash
source venv/bin/activate
```

**Windows**

```powershell
venv\Scripts\activate
```

Install development tools:

```bash
python -m pip install --upgrade pip
python -m pip install build twine pytest
```

Install the package in editable mode:

```bash
python -m pip install -e .
```

---

## Running Tests

```bash
pytest
```

---

## Building the Package

```bash
python -m build
```

Validate the generated distributions:

```bash
python -m twine check dist/*
```

---

## Publishing to PyPI

Upload to TestPyPI:

```bash
python -m twine upload --repository testpypi dist/*
```

After testing, publish to the official PyPI:

```bash
python -m twine upload dist/*
```

Never commit your API tokens or credentials to GitHub.

---

## Requirements

- Python 3.9 or newer.
- pip.
- No third-party runtime dependencies.

---

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

---

## Contributing

Contributions, suggestions, and bug reports are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Add or update tests.
5. Submit a pull request.

---

**TestHellos — Small utilities, simpler Python development.**