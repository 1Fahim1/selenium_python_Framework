# Automation Testing Framework

This project is a modular automation testing framework built using Python and pytest. It is designed to facilitate web UI automation, and evidence generation with a focus on reusability and configurability.

## Project Structure

```
automation-framework
├── configs
│   └── locators.py                --> Web Element locators (e.g. xpaths,css selector, id, etc)
│   └── config.py                  --> Configurations (e.g. url, browser etc)
├── logs                           --> Log files
├── reports                        
│   ├── screenshots                --> Screenshots for each test cases in their particular directory
│   └── report.html                --> Html report for overall test suite
├── tests
│   ├── common                     --> Common reusable methods 
│   ├── test_scripts               --> All the test scripts for test cases
│   └── web_pages                  --> Elements and interaction methods for every webpages
├── utils
│   ├── logger.py                  --> Logger Definition
│   ├── screenshot.py              --> Screenshots Definition
│   └── simulator.py               --> Mouse keyboard simulator 
└── suites
    └── sample_suite.txt           --> Test suite definition
conftest.py                        --> Pre and post definition of a test case
pytest.ini                         --> Configuration file for the pytest testing framework
README.md                          --> Documentation
requirements.txt                   --> Required python modules
run_suite.py                       --> Suite running definition
```

## Features

- **Web UI Automation**: Automate interactions with web applications using Playwright.
- **Screenshot Capture**: Capture screenshots during test execution for evidence.
- **Evidence Generation**: Generate logs and reports for test execution.
- **Logging**: Automatically log each test run and suite execution, including steps, errors, and results, for traceability and debugging.
- **Reusability**: Utilize reusable functions across different test cases.
- **Configurability**: Easily configure settings such as browser type, headless mode, and environment.
- **Test Execution**: Run tests individually or as a suite using pytest.

## Setup Instructions

1. **Clone the Repository**:
   ```
   git clone <repository-url>
   cd selenium_test_automation
   ```

2. **Install Dependencies**:
   Ensure you have Python installed, then run:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure Settings**:
   Modify `.env` to set your desired browser type, base URLs, etc.

4. **Run Tests**:
   pytest -m step_2 -s           --> runs step_2 suite
   

## Usage Guidelines

- Add your test cases in the `teststest_script` directory.
- Utilize the utility functions in `utils` for common operations.
- Capture screenshots evidence using the classes provided in the `reports/screenshot` directory.
- Use `logs` for structured logging of test steps and results.
- check reports by opening `reports/report.html` in browser

For more detailed documentation on each component, please refer to the respective