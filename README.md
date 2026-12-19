# Python Lead Processing System

A Python automation project that cleans, validates, and scores incoming customer leads using reusable functions and rule-based business logic.

## Project Overview

This project simulates a basic lead-processing workflow for a business.

It receives customer records, normalizes their information, validates required fields, rejects invalid records, and assigns scores based on customer budget.

The goal is to build a modular and maintainable Python system that can serve as a foundation for more advanced AI-powered automation workflows.

## Features

- **Data Cleaning:** Normalizes customer names and email addresses.
- **Data Validation:** Checks required fields, email format, and budget values.
- **Exception Handling:** Handles missing fields and invalid data without stopping the entire workflow.
- **Lead Scoring:** Assigns scores based on predefined budget thresholds.
- **Batch Processing:** Processes multiple customer records in one execution.
- **Processing Statistics:** Tracks total, accepted, and rejected leads.
- **Configuration Management:** Keeps scoring thresholds separate from business logic.
- **Unit Testing:** Tests core functions using Python's built-in `unittest` framework.

## Project Structure

```text
week-3-python-automation/
│
├── main.py
├── customer_utils.py
├── config.py
├── test_customer_utils.py
├── README.md
└── .gitignore
```

## Lead Scoring Logic

| Customer Budget | Assigned Score |
|---|---:|
| 15,000 or above | 50 |
| 5,000–14,999 | 30 |
| Below 5,000 | 10 |

These thresholds are configurable in `config.py`.

## Technologies Used

- Python 3
- Requests (for API interaction exercises)
- JSON
- CSV
- Unittest
- Git and GitHub

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Fatima-Kll/week-3-python-automation.git
```

### 2. Navigate to the project directory

```bash
cd week-3-python-automation
```

### 3. Run the application

```bash
python main.py
```

### 4. Run the unit tests

```bash
python -m unittest -v
```

## Testing

The test suite covers:

- Valid customer records.
- Invalid email formats.
- Negative budgets.
- Missing required fields.
- High, medium, and low lead scores.
- Batch processing and accepted/rejected lead counts.
- Correct scores assigned to processed leads.

## Current Limitations

- Email validation uses basic format checks, not complete email-standard validation.
- Lead scoring currently relies only on customer budget.
- Customer records are supplied locally; live CRM integration is not implemented.
- API integration exercises are separate from the current local lead-processing workflow.

## Future Improvements

- Integrate an LLM API for customer information extraction.
- Introduce AI-based lead qualification.
- Connect the workflow to a CRM through REST APIs.
- Store customer records in a database.
- Add structured logging and more robust error handling.

---

**Project:** Week 3 — Python for Automation  
**Focus:** Reusable Python modules, data validation, exception handling, and rule-based lead processing.
