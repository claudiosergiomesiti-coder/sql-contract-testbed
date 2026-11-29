# SQL Contract Testbed

## Descripción

SQL Contract Testbed es una plataforma GRC (Governance, Risk & Compliance) construida sobre PostgreSQL, diseñada para demostrar buenas prácticas de modelado relacional, migraciones versionadas, pruebas automatizadas, CI/CD y desarrollo evolutivo orientado a dominios.

El proyecto comenzó como un framework de validación SQL con PostgreSQL, pgTAP y pg_prove y evolucionó hacia una plataforma completa de gestión de seguridad, riesgo, cumplimiento, auditoría y analítica ejecutiva.

Actualmente el proyecto se encuentra dividido en dos capas principales:

- **Database Platform (V001–V450)**
- **Application Platform (API001+)**

---

# Estado Actual

## Versión actual

```text
v8.0-api-foundation
```

## Estado general

```text
✅ PASS
✅ Operativo
✅ CI/CD estable
✅ API funcionando
✅ Swagger disponible
```

## Última migración SQL

```text
V450
```

## Último hito API

```text
API001–API010
FastAPI Foundation
```

## Última actualización

```text
2026
```

---

# Arquitectura

## Vista general

```text
Frontend (Futuro)
        ↓
FastAPI
        ↓
Application Services
        ↓
SQLAlchemy
        ↓
PostgreSQL
```

---

# Database Platform

## Estado

```text
V001 → V450
✅ Completado
```

---

## Tecnologías

- PostgreSQL 16
- pgTAP
- pg_prove
- Docker Desktop
- Docker Compose
- GitHub Actions
- PowerShell
- WSL2

---

## Capacidades implementadas

### Business

- Sales
- Product Catalog
- Inventory Management
- Warehouse Operations
- Supplier Management
- Procurement
- Financial Analytics
- Customer Loyalty

### Logistics

- Shipping
- Tracking
- Carriers
- Shipment Management

### Monitoring

- Notifications
- Monitoring
- Alerts
- Audit Events
- Audit Summary

### Security

#### Identity & Access Management

- Users
- Roles
- Permissions
- User Permissions
- Role Permissions
- RBAC Foundation

#### Authentication

- Sessions
- Login Events
- Password Policies
- MFA Methods

#### Security Operations

- Security Incidents
- Incident Response

#### Threat Intelligence

- Threat Classifications
- Threat Monitoring

#### Security Analytics

- Security Metrics
- Security Dashboard

---

# Governance, Risk & Compliance

## Governance

- Security Controls
- Control Testing
- Control Effectiveness
- Security Governance

## Risk Management

- Risk Register
- Risk Assessments
- Risk Reviews
- Risk Ownership
- Risk Mitigation
- Risk Escalation

## Compliance

- Compliance Metrics
- Compliance Dashboard
- Compliance Analytics
- Compliance Score

## Policies

- Security Policies
- Policy Exceptions

---

# Audit Platform

## Audit Evidence

- Audit Evidence
- Evidence Reviews

## Audit Findings

- Audit Findings
- Remediation Tracking

## Audit Readiness

- Readiness Assessment
- Validation Workflow
- Closure Validation

---

# Advanced GRC Workflows

## Access Reviews

- Campaigns
- Review Items
- Review Dashboards

## Segregation of Duties

- SoD Rules
- SoD Violations
- SoD Analytics

## Exception Management

- Exception Requests
- Exception Approvals
- Workflow Tracking

## Remediation Management

- Plans
- Tasks
- Tracking
- Closures
- Validations

---

# Analytics Engines

La plataforma ya incorpora motores analíticos internos capaces de calcular métricas, clasificaciones y exposiciones de riesgo.

---

## Risk Score Engine

```text
V401–V410
```

Funciones principales:

- calculate_risk_score()
- classify_risk_score()
- critical_risk_exposure()

---

## Control Effectiveness Engine

```text
V411–V420
```

Funciones principales:

- calculate_control_score()
- classify_control_effectiveness()
- effective_control_exposure()

---

## Compliance Scoring Engine

```text
V421–V430
```

Funciones principales:

- calculate_compliance_score()
- classify_compliance_score()
- overall_compliance_exposure()

---

## Audit Readiness Engine

```text
V431–V440
```

Funciones principales:

- calculate_audit_readiness()
- classify_audit_readiness()
- audit_readiness_exposure()

---

## Executive KPI Engine

```text
V441–V450
```

Funciones principales:

- calculate_executive_kpi()
- classify_executive_kpi()
- executive_risk_exposure()

---

# Application Platform

## Estado

```text
API001–API010
✅ Completado
```

---

## Tecnologías

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic

---

# FastAPI Foundation

Actualmente la aplicación ya dispone de:

```text
✅ Runtime Python

✅ FastAPI

✅ Uvicorn

✅ Swagger

✅ OpenAPI

✅ Routing Foundation
```

---

## Endpoints disponibles

### Health

```http
GET /health
```

### Risk

```http
GET /risk
```

### Compliance

```http
GET /compliance
```

### Audit

```http
GET /audit
```

### Dashboard

```http
GET /dashboard
```

---

# Calidad

## Base de datos

Validada mediante:

- pgTAP
- pg_prove

---

## CI/CD

Pipeline automatizado con:

```text
GitHub Actions
```

Etapas principales:

- Checkout
- Build
- PostgreSQL Validation
- pgTAP Validation
- Bootstrap Execution
- Test Execution

---

## Estado de pruebas

```text
PASS
```

---

# Infraestructura

## Sistema

- Windows 11
- WSL2
- Ubuntu

## Contenedores

- Docker Desktop
- Docker Compose

## Base de datos

```text
contract_db
```

---

# Estructura del Proyecto

```text
sql-contract-testbed

├── sql
│   ├── V001 ... V450
│
├── backend
│   ├── app
│   │   ├── routers
│   │   ├── schemas
│   │   ├── models
│   │   ├── services
│   │   ├── database.py
│   │   └── main.py
│   │
│   └── tests
│
├── bootstrap.sql
├── all-tests.sql
└── .github
```

---

# Roadmap

## Próxima etapa

```text
API011–API020
```

Authentication Layer

Capacidades previstas:

- JWT Authentication
- Users API
- Roles API
- Permissions API
- RBAC API
- Current User Endpoint

---

## Etapas posteriores

```text
API021–API030
Risk API

API031–API040
Compliance API

API041–API050
Audit API

API051–API060
Executive Dashboard API
```

---

# Estado General

```text
✅ PostgreSQL

✅ pgTAP

✅ pg_prove

✅ Docker

✅ GitHub Actions

✅ Business Platform

✅ Logistics Platform

✅ Monitoring Platform

✅ Security Platform

✅ Governance Platform

✅ Risk Platform

✅ Compliance Platform

✅ Audit Platform

✅ Analytics Engines

✅ V450

✅ Python

✅ FastAPI

✅ Swagger

✅ API001–API010

✅ PASS
```

## Objetivo

Construir una plataforma GRC completa que integre:

```text
Governance
Risk
Compliance
Audit
Security
Analytics
APIs
Executive Reporting
```

sobre una arquitectura moderna basada en PostgreSQL y FastAPI.