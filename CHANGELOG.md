# 📦 Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)  
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added
- 🔐 Integrated **HashiCorp Vault** for secret management
- 🐚 Added **Shell-based wrapper script (`entrypoint.sh`)** to inject secrets into ENV
- 🐘 PostgreSQL integration for production-ready backend
- 🐳 **Docker Compose** setup for Vault + PostgreSQL + Django
- 🔑 JWT authentication endpoints: signup, login, refresh
- 🩺 `/api/v1/health/` endpoint for system health checks
- 📄 Example `.env` and Vault secret structure provided
- 🧪 Basic **pytest** suite covering auth endpoints

### Changed
- ⚡ Project structure reorganized to separate `scripts/`, `auth/`, and `config/`
- 🔄 Updated Dockerfile and Compose for multi-service orchestration
- 🛠️ Refined Django settings to support Vault ENV injection

### Fixed
- 🐛 Placeholder secrets removed from code
- 🧹 Cleaned up unused environment variables

### Security
- 🔒 All sensitive information is injected at runtime via Vault, never stored in code
- 🛡️ JWT tokens configured with 15 min access token / 7-day refresh
- 🚫 DEBUG disabled in production Docker environment

---

## [0.1.0] - 2025-10-22

### Added
- 🏗️ Initial Gopher project setup with Django
- 🔐 JWT authentication endpoints: signup, login, refresh
- 🐳 Dockerfile and Docker Compose template for Vault + PostgreSQL + Django
- 🐚 Shell wrapper script for Vault secret injection
- 📡 Health check endpoint `/api/v1/health/`
- 📝 Sample `.env` and Vault secret template

---

## 🔄 Versioning

This project uses **Semantic Versioning** (MAJOR.MINOR.PATCH):

- **MAJOR**: Breaking changes  
- **MINOR**: New backward-compatible features  
- **PATCH**: Backward-compatible bug fixes

---

## 📌 Legend

- 🚀 **Added** - New features  
- 🔧 **Changed** - Existing functionality modifications  
- 🗑️ **Deprecated** - Soon-to-be removed features  
- ❌ **Removed** - Deprecated features removed  
- 🐞 **Fixed** - Bug fixes  
- 🛡️ **Security** - Vulnerability fixes  
- 📈 **Performance** - Optimizations  
- 🧪 **Tests** - Testing related changes
