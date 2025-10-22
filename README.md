# 🦫 Gopher — Secure Django + Vault Integration Demo

> **Gopher** is a lightweight, security-focused demo service built to
> explore **HashiCorp Vault integration** with **Django**, **PostgreSQL**,
> and **JWT authentication**.  
> It showcases how to **inject secrets securely via shell wrappers** before
> application startup — following DevSecOps best practices.

---

## 📚 Table of Contents

* [📝 Introduction](#-introduction)
* [🌟 Features](#-features)
* [🛠️ Technology Stack](#-technology-stack)
* [🏗️ Project Structure](#-project-structure)
* [⚙️ Installation](#-installation)
* [🚀 Vault Integration Flow](#-vault-integration-flow)
* [▶️ Running the Application](#-running-the-application)
* [📡 API Endpoints](#-api-endpoints)
* [🔐 Example Secrets Management](#-example-secrets-management)
* [🧪 Testing](#-testing)
* [🔒 Authentication](#-authentication)
* [📄 License](#-license)
* [📞 Contact](#-contact)

---

## 📝 Introduction

**Gopher** demonstrates a practical and secure way to integrate **HashiCorp
Vault** with a **Django-based web application**.

Instead of hardcoding sensitive values such as:

- `SECRET_KEY`
- Database credentials (`POSTGRES_USER`, `POSTGRES_PASSWORD`)
- JWT signing secrets

…it retrieves them **dynamically** from Vault using a **Shell-based wrapper
** before Django starts.  
This ensures **no sensitive data ever touches the codebase** or Docker
images.

---

## 🌟 Features

* 🔒 Secure secret management via **HashiCorp Vault (KV v2)**
* 🧰 Shell-based wrapper for secret injection (`entrypoint.sh`)
* 🐘 PostgreSQL integration with Vault-managed credentials
* 🧾 JWT authentication with login, signup, and token refresh
* 🧩 Modular Django configuration (`config/settings/dev.py`, `prod.py`)
* 📦 Docker Compose setup for Vault + Django + PostgreSQL
* 🩺 `/api/v1/health/` endpoint for health checks
* ⚙️ Ready for extension with **AppRole**, **Transit**, or **Dynamic DB
  credentials**

---

## 🛠️ Technology Stack

| Technology            | Purpose                       | Version |
|-----------------------|-------------------------------|---------|
| Python                | Programming Language          | 3.12+   |
| Django                | Web Framework                 | 5.x+    |
| Django REST Framework | API Layer                     | latest  |
| SimpleJWT             | JWT Authentication Middleware | latest  |
| PostgreSQL            | Relational Database           | 15.x+   |
| HashiCorp Vault       | Secrets Management Engine     | 1.17+   |
| Docker / Compose      | Container Orchestration       | 20.x+   |

---

## 🏗️ Project Structure

```bash
Gopher/
├── auth/                    # JWT-based authentication (signup, login, refresh)
├── config/                  # Django settings and environment setup
│   ├── settings/
│   │   ├── base.py
│   │   ├── dev.py
│   │   └── prod.py
│   └── urls.py
├── scripts/
│   └── entrypoint.sh        # Shell wrapper for Vault → ENV → Django startup
├── docker-compose.yml       # Vault + Django + PostgreSQL stack
├── Dockerfile
├── manage.py
├── requirements.txt
├── SAMPLE_ENV.txt
└── docs/
    └── APIs.postman_collection.json
```

---

## ⚙️ Installation

### Prerequisites
- Python 3.12+

- Docker & Docker Compose

- HashiCorp Vault (local container or remote)

- Vault token with permission to read from KV path (e.g., secret/data/django)

---

## 🚀 Vault Integration Flow

### 🔧 Secret Management Overview
Gopher uses a Shell-based wrapper script (entrypoint.sh) to:

1. Authenticate with Vault using a token 
2. Read secrets from a KV v2 path

3.Export secrets as environment variables

4.Launch Django with gunicorn or runserver

### 🧩 Example: scripts/entrypoint.sh

```bash

#!/bin/sh
set -e

echo "[*] Authenticating to Vault..."
vault login $VAULT_TOKEN >/dev/null

echo "[*] Fetching secrets from Vault..."
export SECRET_KEY=$(vault kv get -field=SECRET_KEY secret/data/django)
export POSTGRES_USER=$(vault kv get -field=POSTGRES_USER secret/data/django)
export POSTGRES_PASSWORD=$(vault kv get -field=POSTGRES_PASSWORD secret/data/django)
export POSTGRES_DB=$(vault kv get -field=POSTGRES_DB secret/data/django)

echo "[*] Starting Django server..."
exec python manage.py runserver 0.0.0.0:8000
```

[!NOTE] 🔐 Note: In production, use AppRole or Kubernetes Auth instead of direct
token login.

---

## ▶️ Running the Application

### 🐳 With Docker Compose

```bash
docker-compose up --build
```

Django: http://localhost:8000

Vault UI: http://localhost:8200

PostgreSQL: localhost:5432

#### 🧠 Local (non-Docker) Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp SAMPLE_ENV.txt .env
# Populate .env with Vault token and URL

bash scripts/entrypoint.sh
```

---

## 📡 API Endpoints

Method Endpoint Description
POST /api/v1/auth/signup/ Register a new user
POST /api/v1/auth/login/ Obtain JWT access/refresh tokens
POST /api/v1/auth/login/refresh/ Refresh JWT access token
GET /api/v1/health/ Health check endpoint

### 🔐 Example Secrets Management

Example Vault path: secret/data/django

```json

{
  "data": {
    "SECRET_KEY": "django-insecure-supersecretkey",
    "POSTGRES_USER": "gopher_admin",
    "POSTGRES_PASSWORD": "vaultrocks123",
    "POSTGRES_DB": "gopher_db"
  }
}

```

Retrieve via CLI:

```bash

vault kv get secret/data/django
```

---

## 🧪 Testing

```bash
pytest
```

Unit & integration tests with pytest-django

Includes authentication flow and health check coverage

## 🔒 Authentication

| Component                  | Description                            |
|----------------------------|----------------------------------------|
| **SimpleJWT**              | Handles token generation and refresh   |
| **Access Token Lifetime**  | 15 minutes                             |
| **Refresh Token Lifetime** | 7 days                                 |
| **Required Header**        | `Authorization: Bearer <access_token>` |

---

## 📄 License

MIT License — see LICENSE for details.

---

### 📞 Contact

### Navid Soleymani
- 📧 navidsoleymani@ymail.com
- 🔗 github.com/navidsoleymani

---

<p align="center"><em>Gopher — A secure, minimal, and Vault-powered Django demo for modern DevSecOps teams. 🦫</em></p>