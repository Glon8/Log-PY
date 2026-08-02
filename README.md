# Logs-PY

**Logs-PY** is a lightweight Python logging utility that provides structured log output with timestamps, log levels, file and directory information, and source line references.

It is designed to simplify debugging while keeping log formatting consistent, informative, and easy to read.

## Features

- Timestamped log entries
- Built-in log levels
- Custom log tags
- File and directory information
- Source line references
- Consistent log formatting
- Lightweight and easy to integrate

## Installation

Install the package directly from GitHub using pip:

```bash
pip install git+https://github.com/Glon8/Logs-PY.git
```

## Usage

Import the library into your project:

```python
from logs_py import log, debugOff, setDebug, setConfig
```

## API Reference

By default, **Logs-PY** has logging **enabled**.

The library provides four functions for creating logs and configuring logging behavior.

| Function | Description |
|----------|-------------|
| `log(...args)` | Prints a log entry with the provided arguments. Accepts regular values or a custom object containing `tag` and `data` fields. Supports custom tags as well as the built-in tags: `i` (Info), `w` (Warning), and `e` (Error). |
| `debugOff()` | Disables all log output. |
| `setDebug(state)` | Enables or disables logging. Accepts a boolean value (`True` to enable, `False` to disable). |
| `setConfig(settings)` | Configures additional log properties using an object. Available options are `timestamp`, `path` (file name), and `line` (source line reference). Each option accepts a boolean value. |

### Example

```python
log("Application started")
log({"tag": "AUTH", "data": "User signed in"})
log({"tag": "w", "data": "Low memory"})

setDebug(False)
setDebug(True)

setConfig({
    "timestamp": True,
    "path": True,
    "line": False
})
```

## Project Status

✅ **Finished**
