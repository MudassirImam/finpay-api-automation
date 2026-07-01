# 💳 FinPay API Automation Framework

> Enterprise-grade API Automation Framework for Banking & FinTech Applications using Python, Requests, Pytest, SQL Validation, GitHub Actions, Docker and Jenkins.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pytest](https://img.shields.io/badge/Pytest-Testing-green)
![Requests](https://img.shields.io/badge/Requests-HTTP-orange)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub_Actions-success)
![Docker](https://img.shields.io/badge/Docker-Container-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

# 📌 Project Overview

FinPay API Automation Framework is a production-style API automation project that simulates testing a modern Banking / FinTech platform.

The framework demonstrates how enterprise QA Automation Engineers validate REST APIs, business rules, database consistency, authentication, and end-to-end financial transactions using Python.

Unlike demo CRUD APIs, this project focuses on realistic banking workflows including:

- Customer onboarding
- Account creation
- Beneficiary management
- Fund transfers
- Transaction history
- Balance verification
- Statement generation

---

# 🎯 Objectives

- Build reusable API automation framework
- Validate REST APIs
- Verify business logic
- Perform SQL database validation
- Execute End-to-End banking workflows
- Integrate CI/CD pipelines
- Demonstrate enterprise automation best practices

---

# 🏦 Banking Modules

```
Authentication
│
├── Customer
├── Accounts
├── Beneficiaries
├── Transactions
├── Payments
├── Statements
└── Audit Logs
```

---

# 🏗 Architecture

```text
                            +----------------------+
                            |   Swagger/OpenAPI    |
                            +----------+-----------+
                                       |
                                       |
                              API Documentation
                                       |
                                       ▼
                       +-----------------------------+
                       |     Python Requests Layer   |
                       +-----------------------------+
                                       |
            ----------------------------------------------------
            |                  |                 |              |
            ▼                  ▼                 ▼              ▼
       Auth Client       API Client       Payload Builder   Validators
            |                  |                 |              |
            ----------------------------------------------------
                               |
                               ▼
                     Banking REST API (FastAPI)
                               |
              ---------------------------------------
              |                 |                   |
              ▼                 ▼                   ▼
         Customer API      Account API       Payment API
              |                 |                   |
              ---------------------------------------
                               |
                               ▼
                        SQLite / PostgreSQL
                               |
              ---------------------------------------
              |                  |                  |
              ▼                  ▼                  ▼
      Data Validation     Business Rules     SQL Verification
                               |
                               ▼
                      Pytest Execution Engine
                               |
               ------------------------------------
               |                |                 |
               ▼                ▼                 ▼
         HTML Reports     Allure Reports     Logs
                               |
                               ▼
                    GitHub Actions / Jenkins
```

---

# 📁 Project Structure

```text
finpay-api-automation/

│
├── api/
│      auth_api.py
│      customer_api.py
│      account_api.py
│      payment_api.py
│      transaction_api.py
│
├── payloads/
│      customer_payload.py
│      payment_payload.py
│
├── database/
│      db.py
│      queries.py
│
├── schemas/
│      customer_schema.json
│      account_schema.json
│      payment_schema.json
│
├── utils/
│      api_client.py
│      logger.py
│      faker_data.py
│      helpers.py
│
├── config/
│      config.py
│      environments.py
│
├── tests/
│      test_login.py
│      test_customer.py
│      test_account.py
│      test_transfer.py
│      test_transactions.py
│
├── reports/
│
├── logs/
│
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── Jenkinsfile
├── README.md
└── .github/
       workflows/
             api.yml
```

---

# ⚙ Technology Stack

| Area | Technology |
|------|------------|
| Language | Python |
| HTTP Client | Requests |
| Test Runner | Pytest |
| API Documentation | Swagger/OpenAPI |
| Database | SQLite / PostgreSQL |
| Schema Validation | JSON Schema |
| Test Data | Faker |
| Reporting | Pytest HTML / Allure |
| Logging | Python Logging |
| CI | GitHub Actions |
| CD | Jenkins |
| Container | Docker |
| Version Control | Git |

---

# 🚀 Features

## Authentication

- Bearer Token
- Token Refresh
- Invalid Token Validation
- Unauthorized Access Testing

---

## API Validation

- Status Code Validation
- Response Schema Validation
- Header Validation
- Response Time Validation
- Contract Validation

---

## Business Validation

Examples:

✔ Account balance updates

✔ Duplicate customer prevention

✔ Invalid transfers

✔ Beneficiary verification

✔ Insufficient balance

✔ Daily transfer limits

✔ Currency validation

---

## Database Validation

The framework verifies that every successful API transaction updates the database correctly.

Example:

```
Transfer ₹1000

↓

API returns Success

↓

Verify Account Balance

↓

Verify Transaction Table

↓

Verify Ledger Entry
```

---

## End-to-End Banking Flow

```
Create Customer

↓

Open Savings Account

↓

Deposit Funds

↓

Add Beneficiary

↓

Transfer Money

↓

Verify Transaction

↓

Validate Database

↓

Download Statement
```

---

# 🧪 Test Categories

- Functional Testing

- Integration Testing

- Regression Testing

- End-to-End Testing

- Negative Testing

- API Contract Testing

- Database Validation

- Data Integrity Testing

- Response Time Validation

---

# ▶ Running Tests

Install dependencies

```bash
pip install -r requirements.txt
```

Run all tests

```bash
pytest
```

Run smoke suite

```bash
pytest -m smoke
```

Run regression suite

```bash
pytest -m regression
```

Run parallel execution

```bash
pytest -n auto
```

Generate HTML report

```bash
pytest --html=reports/report.html
```

---

# 🔍 Sample Assertions

```python
assert response.status_code == 200

assert response.json()["balance"] == 5000

assert response.elapsed.total_seconds() < 0.5

assert database_balance == api_balance

validate_json_schema(response)
```

---

# 🔄 CI/CD Pipeline

Every Pull Request automatically executes:

```
Checkout Repository

↓

Install Dependencies

↓

Execute API Tests

↓

Generate HTML Report

↓

Upload Artifacts

↓

Publish Test Results
```

Supported CI platforms:

- GitHub Actions
- Jenkins

---

# 🐳 Docker

Build

```bash
docker build -t finpay-api .
```

Run

```bash
docker run finpay-api
```

---

# 📊 Reports

Supports:

- Pytest HTML Report

- Allure Report

- Execution Logs

- GitHub Actions Artifacts

---

# 📈 Future Enhancements

- OAuth2 Authentication

- JWT Validation

- Kafka Event Validation

- Performance Testing

- Azure DevOps Pipeline

- Docker Compose

- PostgreSQL Container

- Kubernetes Deployment

- Mock Services

- Pact Contract Testing

---

# 👨‍💻 Author

**Mudassir Imam**

Senior QA Automation Engineer

Skills:

- Python
- Requests
- Pytest
- API Automation
- SQL Validation
- Jenkins
- GitHub Actions
- Docker
- Banking Domain
- FinTech Testing

---

## ⭐ If you found this project useful, don't forget to Star the repository!