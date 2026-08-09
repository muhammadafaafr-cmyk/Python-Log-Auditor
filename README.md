# Security Log Auditor

A lightweight, modular Python command-line utility designed to parse system and application logs, isolate high-severity threat events (`ERROR`, `WARNING`, `CRITICAL`), and export structured JSON intelligence reports for downstream analysis.

## 🚀 Features

- **CLI-Driven Pipeline:** Accepts dynamic input log paths and output JSON destinations straight from terminal arguments (`sys.argv`).
- **Targeted Threat Filtering:** Case-insensitively flags critical log levels while automatically skipping blank lines and malformed entries.
- **Structured Metadata Extraction:** Splices raw unstructured log strings into clean key-value pairs (`date`, `time`, `level`, and `message`).
- **Defensive Error Handling:** Safely catches missing files (`FileNotFoundError`), permission restrictions (`PermissionError`), and unexpected line formats to prevent runtime crashes.
- **Formatted JSON Export:** Serializes parsed log data into human-readable, indented JSON (`indent=4`).

## 📋 Requirements

- **Python 3.6+**
- Standard built-in Python libraries (`sys`, `json`) — no external dependencies required!

## ⚡ Usage

Run the auditor from your terminal by passing the target log file and desired JSON output path:

```bash
python3 Log_auditor.py <path_to_input_log> <path_to_output_json>
