# humanerrors 🐍

> Convert Python exceptions into human-readable explanations — designed for beginners, interns, and educators.

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**humanerrors** is a lightweight Python library that transforms cryptic Python error messages into clear, actionable explanations. No AI, no internet connection required — just simple, rule-based error explanations.

## ✨ Features

- 🎯 **Human-readable explanations** for common Python errors
- 🔧 **Actionable fix suggestions** to help you resolve issues quickly
- 🖥️ **CLI tool** to run scripts and get friendly error output
- 📚 **Perfect for learning** — great for beginners, educators, and mentors
- 🚫 **No AI / No LLM** — fully offline, rule-based
- 🪶 **Zero dependencies** — pure Python

## 📦 Installation

```bash
pip install humanerrors
```

Or install from source:

```bash
git clone https://github.com/sundaradh/humanerrors.git
cd humanerrors
pip install -e .
```

## 🚀 Quick Start

### Python API

```python
from humanerrors import explain

try:
    x = 10 / 0
except Exception as e:
    explain(e)
```

**Output:**

```
❌ ZeroDivisionError
👉 You tried to divide a number by zero.
📌 You tried to divide a number by zero, which is mathematically undefined.
✔ Fix: Check that the denominator is not zero before dividing. Use an if statement or try-except block to handle this case.
```

### Getting Explanation Without Printing

```python
from humanerrors import get_explanation

try:
    result = int("not_a_number")
except Exception as e:
    exp = get_explanation(e)
    print(f"Error type: {exp.error_type}")
    print(f"Summary: {exp.summary}")
    print(f"Fix: {exp.fix}")
```

### CLI Tool

Run any Python script with human-readable error output:

```bash
humanerrors yourscript.py
```

With additional options:

```bash
# Show full Python traceback along with explanation
humanerrors --show-traceback yourscript.py

# Disable colored output
humanerrors --no-color yourscript.py

# Pass arguments to your script
humanerrors yourscript.py arg1 arg2

# List all supported error types
humanerrors --list-errors
```

## 📋 Supported Errors

| Error Type | Description |
|------------|-------------|
| `ZeroDivisionError` | Division by zero |
| `TypeError` | Wrong type for operation |
| `NameError` | Undefined variable or name |
| `KeyError` | Missing dictionary key |
| `IndexError` | Index out of range |
| `AttributeError` | Missing attribute or method |
| `ImportError` | Module import failure |
| `ModuleNotFoundError` | Module not found |
| `ValueError` | Invalid value for function |
| `FileNotFoundError` | File or directory not found |

Unknown errors are also handled gracefully with a generic message.

## 📖 Examples

### TypeError

```python
from humanerrors import explain

try:
    result = "hello" + 123
except Exception as e:
    explain(e)
```

```
❌ TypeError
👉 You used the wrong type for an operation or function.
📌 You tried to concatenate incompatible types. For example, you cannot directly join a string with a number.
✔ Fix: Check the types of your variables. Use type() to inspect them, and convert types if needed (e.g., str(), int(), float()).
```

### KeyError

```python
from humanerrors import explain

try:
    data = {"name": "Alice"}
    print(data["age"])
except Exception as e:
    explain(e)
```

```
❌ KeyError
👉 You tried to access a dictionary key that doesn't exist.
📌 You tried to access the key 'age' in a dictionary, but this key does not exist.
✔ Fix: Use the .get() method with a default value (e.g., my_dict.get('key', default_value)), or check if the key exists using 'if key in my_dict:' before accessing it.
```

### NameError

```python
from humanerrors import explain

try:
    print(undefined_variable)
except Exception as e:
    explain(e)
```

```
❌ NameError
👉 You used a variable or name that doesn't exist.
📌 The variable or name 'undefined_variable' was used before it was defined, or it was misspelled.
✔ Fix: Make sure the variable is defined before you use it. Check for typos in the variable name. If it's a function or module, make sure it's imported.
```

## 🔧 API Reference

### `explain(exception, *, stream=None, show_traceback=True, use_color=None)`

Explain an exception and print it to the console.

**Parameters:**
- `exception`: The exception to explain
- `stream`: Output stream (default: `sys.stderr`)
- `show_traceback`: Show file/line information (default: `True`)
- `use_color`: Use ANSI colors (auto-detected if `None`)

**Returns:** `Explanation` object

### `get_explanation(exception)`

Get an explanation without printing.

**Parameters:**
- `exception`: The exception to explain

**Returns:** `Explanation` object with attributes:
- `error_type`: Exception type name
- `message`: Original error message
- `summary`: Human-readable summary
- `cause`: What caused the error
- `fix`: Suggested fix
- `is_known`: Whether the error has a specific rule

### `supported_errors()`

Get a list of all supported error types.

**Returns:** List of exception type names

## 🧪 Running Tests

```bash
# Install pytest
pip install pytest

# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_explain.py
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Adding New Error Rules

1. Create a new file in `humanerrors/rules/` (e.g., `myerror.py`)
2. Define the `RULE` dictionary:

```python
def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    return "Description of what caused this error."

RULE = {
    "summary": "Short human-readable summary",
    "cause": _get_cause,  # Can be a callable or a string
    "fix": "Concrete fix suggestion",
}
```

3. Register the rule in `humanerrors/rules/__init__.py`
4. Add tests in `tests/test_rules.py`

### Development Setup

```bash
# Clone the repository
git clone https://github.com/sundaradh/humanerrors.git
cd humanerrors

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .

# Install dev dependencies
pip install pytest

# Run tests
pytest tests/ -v
```

### Code Style

- Follow PEP 8
- Use type hints
- Write docstrings for public functions
- Keep it simple and readable

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by the need for better error messages in Python education
- Built for beginners, by developers who remember being beginners

---

**Made with ❤️ for Python learners everywhere**
