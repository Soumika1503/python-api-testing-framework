# Python API Automation Framework

A practice project built using Python, Requests, and Pytest to automate API testing against the DummyJSON API.

## Tech Stack
- Python
- Requests
- Pytest
- Pytest-HTML
- Logging

## Features
- GET, POST, PUT, PATCH, and DELETE API testing
- Positive and negative test scenarios
- Response body and header validation
- Positive and negative authentication testing
- Reusable API helper methods
- Pytest fixtures and parametrization
- Execution logging
- HTML test reports

## Project Structure

```text
python-api-testing-framework/
├── tests/
│   └── test_products_api.py
├── utils/
│   ├── api_helpers.py
│   └── logger.py
├── reports/
├── requirements.txt
└── .gitignore
```

## Setup

Clone the repository:

```bash
git clone https://github.com/Soumika1503/python-api-testing-framework.git
cd python-api-testing-framework
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -v
```

## Generate HTML Report

```bash
python -m pytest -v --html=reports/report.html --self-contained-html
```

The report contains test execution results, including passed and failed tests.

## Note

This project uses DummyJSON as a practice API. Create, update, and delete operations are simulated by the service and are not permanently stored.
