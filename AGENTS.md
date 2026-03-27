# AGENTS.md

This file contains guidelines and instructions for AI agents working in this repository.

## Project Overview

This is a Python-based AI agent that connects to NVIDIA's API to organize files in a Windows environment. The agent uses tool calling to list and move files in the Downloads folder.

## Build/Lint/Test Commands

### Python Execution
```bash
python agent.py
python test_connect.py
```

### Linting (if configured)
```bash
flake8 .
pylint **/*.py
```

### Testing
```bash
python -m pytest
python -m pytest test_connect.py -v
python -m pytest -k "test_name"
```

## Code Style Guidelines

### General
- Use 4 spaces for indentation (not tabs)
- Maximum line length: 100 characters
- Add docstrings to all functions and classes
- Use `print()` statements for console output with emojis as shown in existing code

### Imports
- Group imports in this order:
  1. Standard library (os, sys, shutil)
  2. Third-party packages (openai, dotenv)
- Use absolute imports
- Example:
```python
import os
import shutil
from openai import OpenAI
from dotenv import load_dotenv
```

### Naming Conventions
- Use `snake_case` for variables, functions, and methods
- Use `PascalCase` for classes
- Use `UPPERCASE` for constants
- Be descriptive: `list_downloads` not `ls_dl`

### Folder Naming Convention
- All new folders created for organization must start with "AG_"
- Example: `AG_AI_Learning`, `AG_Financial`, `AG_Media`
- This prefix distinguishes auto-organized folders from manually created ones

### Type Hints
- Add type hints to function parameters and return types
- Example:
```python
def move_file(filename: str, category: str) -> str:
```

### Error Handling
- Always wrap API calls and file operations in try-except blocks
- Catch specific exceptions when possible
- Include error type and details in output:
```python
except Exception as e:
    print(f"Error Type: {type(e).__name__}")
    print(f"Error Details: {str(e)}")
```

## Available Agent Tools

The agent exposes the following Python functions as tools for the LLM:

### `list_downloads()`
Lists all files in the Downloads folder.

**Returns:** `list[str]` - List of filenames in `C:/Users/uzer/Downloads`

**Example response:**
```python
["file1.pdf", "image.png", "document.docx"]
```

### `move_file(filename: str, category: str) -> str`
Moves a file from Downloads to a subfolder.

**Parameters:**
- `filename` - Name of file to move (must exist in Downloads)
- `category` - Target folder name (created if doesn't exist)

**Returns:** `str` - Success message

**Example:**
```python
move_file("invoice.pdf", "Work/Documents")
```

### Adding New Tools
1. Define the Python function in `agent.py`
2. Add tool definition to the `tools` list with name and description
3. Add handler logic in `run_agent_loop()` to execute the function

## Project-Specific Guidelines

### Windows Path Handling
- All file paths use Windows format: `C:/Users/uzer/Downloads`
- Use `os.path.join()` for path construction
- Check paths exist with `os.path.exists()` before operations
- Use forward slashes for Python compatibility

### Character Encoding
- Handle Hebrew filenames as literal strings
- Wrap file paths in double quotes to handle spaces and Hebrew text
- Test file operations with non-ASCII characters

### File Operations
- Use `os.makedirs(path, exist_ok=True)` for directory creation
- Validate file existence before moving
- All organization folders must use "AG_" prefix

### API Configuration
- API keys must be stored in `.env` file
- Load environment variables with `load_dotenv()`
- Use `os.environ.get()` to retrieve API keys
- Default API endpoint: `https://integrate.api.nvidia.com/v1`
- Default model: `meta/llama-3.1-70b-instruct`

### Agent System Prompts
- System prompts should include operational rules
- Always specify path format requirements
- Include encoding and quoting guidelines

## Environment Setup

Required environment variables in `.env`:
```
NVIDIA_API_KEY=your_api_key_here
```

## File Structure
```
.
├── agent.py              # Main agent implementation
├── test_connect.py       # API connection test
├── .env                  # Environment variables (not committed)
└── AGENTS.md             # This file
```

## Downloads Organization Structure

The agent organizes files in `C:/Users/uzer/Downloads` into these folders:

| Folder | Contents |
|--------|----------|
| `AG_AI_Learning` | Jupyter notebooks, ML/DL images, study materials |
| `AG_Financial` | Trading bots, stock alerts, holdings, reports |
| `AG_Media` | Screenshots, photos, videos, audio files |
| `AG_Media/WhatsApp` | All WhatsApp images and scans |
| `AG_Documents` | PDFs, DOCs, spreadsheets, receipts |
| `AG_Code` | APKs, Python scripts, Frida tools, notes |
| `AG_Utilities` | Installers, drivers, system tools |
| `AG_Archives` | ZIP files, backups, old projects |

## Testing Guidelines

### Running Tests
- Individual test files can be run directly: `python test_connect.py`
- Add new tests as separate Python files following the pattern `test_*.py`

### Test Structure
- Use try-except for error validation
- Print success/failure status clearly
- Include helpful error messages with troubleshooting tips

## Security Notes

- Never commit `.env` files containing API keys
- Validate all file paths before operations
- Handle exceptions gracefully to avoid exposing system details
