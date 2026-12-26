# SQL Contract Testbed

## Descripción

SQL Contract Testbed es una plataforma GRC (Governance, Risk & Compliance) construida sobre PostgreSQL, diseñada para demostrar buenas prácticas de modelado relacional, migraciones versionadas, pruebas automatizadas, CI/CD y desarrollo evolutivo orientado a dominios.

El proyecto comenzó como un framework de validación SQL con PostgreSQL, pgTAP y pg_prove y evolucionó hacia una plataforma completa de gestión de seguridad, riesgo, cumplimiento, auditoría y analítica ejecutiva.

Actualmente el proyecto se encuentra dividido en dos capas principales:

- Database Platform (V001–V450)
- Application Platform (API001+)

---

## Estado Actual

### Versión actual

v8.45-api236-platform-complete

### Estado general

✅ PASS  
✅ Operativo  
✅ CI/CD estable  
✅ FastAPI funcionando  
✅ Swagger disponible  
✅ PostgreSQL integrado  
✅ SQLAlchemy integrado  
✅ Executive Analytics operativo

### Última migración SQL

V450

### Último hito API

API233–API236

Dashboard Snapshots

### Última actualización

2026

---

## Application Platform

### Estado

API001–API236

✅ Completado

### Tecnologías

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic
- PostgreSQL

---

## FastAPI Foundation

Actualmente la aplicación dispone de:

✅ Runtime Python  
✅ FastAPI  
✅ Uvicorn  
✅ Swagger  
✅ OpenAPI  
✅ SQLAlchemy  
✅ PostgreSQL Integration  
✅ API Platform

---

## Dominios Implementados

### Identity & Access Management

✅ Users  
✅ Roles  
✅ Permissions  
✅ Role Permissions  
✅ User Permissions

### Authentication

✅ Sessions  
✅ Login Events  
✅ Password Policies  
✅ MFA Methods

### Security Operations

✅ Security Incidents  
✅ Incident Responses

### Threat Intelligence

✅ Threat Classifications

### Security Analytics

✅ Security Metrics

### Governance

✅ Security Controls  
✅ Control Effectiveness  
✅ Control Tests  
✅ Control Scoring Model

### Compliance

✅ Security Policies  
✅ Policy Exceptions  
✅ Compliance Metrics  
✅ Compliance Scoring Model

### Audit

✅ Audit Events  
✅ Audit Evidence  
✅ Evidence Reviews  
✅ Audit Findings

### Remediation

✅ Finding Remediations  
✅ Remediation Plans  
✅ Remediation Tasks  
✅ Remediation Tracking  
✅ Remediation Closures  
✅ Closure Validations  
✅ Validation Approvals

### Audit Readiness

✅ Audit Readiness  
✅ Audit Readiness Model  
✅ Readiness Reviews

### Risk Management

✅ Risk Register  
✅ Risk Assessments  
✅ Risk Reviews  
✅ Risk Owners  
✅ Risk Mitigations  
✅ Risk Escalations  
✅ Risk Scoring Model

### Access Reviews

✅ Access Review Campaigns  
✅ Access Review Items

### Segregation of Duties (SoD)

✅ SoD Rules  
✅ SoD Violations

### Exception Management

✅ Exception Requests  
✅ Exception Approvals

### Executive Analytics

✅ Executive Metrics  
✅ Executive KPI Model  
✅ Dashboard Snapshots

---

## Estado Actual del Desarrollo API

### APIs completadas y validadas

API028–API236 ✅

### Cobertura actual

✅ Más de 50 entidades de negocio

✅ Más de 60 tablas PostgreSQL

✅ Routers FastAPI

✅ Services SQLAlchemy

✅ Swagger/OpenAPI

✅ Validación PostgreSQL

---

## Arquitectura

Frontend / Apps
        ↓
FastAPI
        ↓
Application Services
        ↓
SQLAlchemy
        ↓
PostgreSQL
        ↓
Analytics Engines
        ↓
Executive Reporting

---

## Executive Platform

### Motores implementados

✅ Risk Scoring Engine

✅ Control Effectiveness Engine

✅ Compliance Scoring Engine

✅ Audit Readiness Engine

✅ Executive KPI Engine

### APIs Analíticas

✅ Risk Scoring Model

✅ Control Scoring Model

✅ Compliance Scoring Model

✅ Executive KPI Model

✅ Executive Metrics

✅ Dashboard Snapshots

---

## Roadmap

### Estado actual

API028–API236 ✅

### Próxima fase

- Pydantic Schemas
- CRUD Completo
- Search & Filtering
- Pagination
- Executive Dashboards
- Metadata Driven UI
- Frontend Platform

---

## Estado General

✅ PostgreSQL

✅ pgTAP

✅ pg_prove

✅ Docker

✅ GitHub Actions

✅ FastAPI

✅ SQLAlchemy

✅ Swagger

✅ OpenAPI

✅ V450

✅ API001–API236

✅ PASS

---

## Objetivo

Construir una plataforma GRC empresarial capaz de soportar múltiples aplicaciones mediante un modelo canónico compartido de:

- Governance
- Risk
- Compliance
- Audit
- Security
- Analytics
- Executive Reporting
- API Platform
- Dashboard Platform

sobre una arquitectura moderna basada en PostgreSQL, SQLAlchemy y FastAPI.



API276 - Relationship Response Models
Status: COMPLETE
 
Automatically extends Response Models with
related entity fields.
 
Example:
 
class MfaMethodResponse(BaseModel):
 
    id: int
    user_id: int
 
    users_username: str | None = None
    users_email: str | None = None
 
Source:
 
related_columns_metadata
relationship_metadata

API277 - Typed Relationship Response Models
Status: COMPLETE
 
Relationship fields now preserve PostgreSQL types.
 
Examples:
 
users_username -> str
users_email -> str
users_role_id -> int
users_created_at -> datetime
 
Uses:
 
related_columns_metadata
TYPE_MAP

---

## API300 - Automated Security Tests
Status: IN PROGRESS

Security regression tests for API298 and API299.

Test file:
tests/test_api300_security.py

Validated checks:
- Authorized main resources: users and roles.
- Unauthorized main resource: carriers.
- Authorized nested collection configuration.
- Unauthorized nested collection configuration.
- Exclusion of session_token from sessions.
- Generator rejection of unauthorized main resources.
- Static AST checks for nested authorization guards.

Validation command:
python -m unittest discover -s tests -p "test_api300_security.py" -v

Last confirmed result:
Ran 7 tests
OK

Isolated runtime validation: PASSED
- Unauthorized users collection blocked.
- API299 WARNING emitted.
- UserNestedResponse and users collection excluded.
- result_users queries not generated.
- Authorized role_permissions preserved.
- Generated schema, service and router compiled successfully.

Pending:
- Final Git review and publication.
