# File Integrity Monitor Using Python

## Project Overview

This project is a Python-based File Integrity Monitoring tool that uses the SHA-256 cryptographic hashing algorithm to monitor files for unexpected changes.

The program creates a baseline of file hashes and compares subsequent scans against the saved baseline to identify modified, deleted and newly created files.

## Project Objectives

- Understand how SHA-256 hashing works.
- Generate and store file hashes.
- Monitor files for changes.
- Detect modified, deleted and newly created files.
- Generate basic security reports.

## Technologies Used

- Python 3
- SHA-256
- JSON
- VS Code
- GitHub

## Project Structure

```text
File Integrity Monitor/
│
├── integrity_monitor.py
├── README.md
├── requirements.txt
├── .gitignore
├── monitored_files/
│   ├── document.txt
│   ├── passwords.txt
│   └── notes.txt
└── screenshots/
```

## Testing

The project can be tested by:

- Modifying an existing file.
- Deleting an existing file.
- Creating a new file.

The program should identify each change during the next integrity scan.

## What I Learned

Through this project, I gained practical experience with:

- Python file handling.
- Cryptographic hashing using SHA-256.
- JSON data storage.
- File integrity monitoring.
- Basic security monitoring and change detection.