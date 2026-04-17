# hacaton

Automated tests for Microsoft Word document creation and manipulation using Python.

## Overview

This project contains automated test scripts that interact with Microsoft Word through GUI automation using `pyautogui`. The tests create Word documents, input text, save them, and verify the content using `python-docx`.

## Requirements

- Python 3.x
- Microsoft Word installed on Windows
- Required Python packages:
  - `pyautogui`
  - `python-docx`

## Installation

1. Install the required Python packages:
   ```bash
   pip install pyautogui python-docx
   ```

2. Ensure Microsoft Word is installed and accessible at the default path:
   `C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE`
   
   If Word is installed elsewhere, update the `word_path` variable in the test scripts.

## Test Files

1. `test_word_simple.py` - Simple test that directly automates Word without a class wrapper
2. `test_word_automation.py` - More structured test using a `WordApp` class to encapsulate Word interactions

## Running the Tests

Execute either test script directly with Python:

```bash
python test_word_simple.py
```

or

```bash
python test_word_automation.py
```

## How It Works

1. Launches Microsoft Word
2. Creates a new document (Ctrl+N)
3. Types specified text into the document
4. Saves the document to a temporary file (Ctrl+S)
5. Closes Word (Alt+F4)
6. Verifies the saved document contains the expected text using python-docx
7. Cleans up the temporary file

## Notes

- These tests are designed to run on Windows with Microsoft Word installed
- The tests use absolute coordinates and timing that may need adjustment based on your system performance
- Ensure no other Word instances are interfering with the test execution
- The tests create temporary files in your system's temp directory and automatically clean them up

## Limitations

- Requires interactive desktop session (won't work in headless environments)
- Depends on specific timing that may fail on slower systems
- Only tested with Microsoft Word (may not work with other Office suites)