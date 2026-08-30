# Automated PDF Downloader

Python automation script that downloads PDF editions from a public web source and stores them locally with timestamp-based filenames.

## Overview

The project automates a repetitive document-download workflow using Python and HTTP requests. Each downloaded file is saved to a target directory with a unique date-and-time filename to prevent accidental overwrites.

## Features

- Automated PDF download
- Automatic destination-folder creation
- Timestamp-based file naming
- HTTP status validation
- Timeout handling
- Basic exception handling

## Tech Stack

- Python
- Requests
- Python standard library (`datetime`, `os`)

## Running the Project

Install the dependency:

```bash
pip install requests
```

Run the script:

```bash
python main.py
```

## Notes

The current implementation uses a fixed source URL and local destination path as a proof of concept. These values can be moved to configuration or environment variables for broader reuse.

## Author

Developed by **Gustavo Henrique Pires**.
