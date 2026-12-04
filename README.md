# SQL Contract Testbed

## Descripción

SQL Contract Testbed es una plataforma GRC (Governance, Risk & Compliance) construida sobre PostgreSQL, diseñada para demostrar buenas prácticas de modelado relacional, migraciones versionadas, pruebas automatizadas, CI/CD y desarrollo evolutivo orientado a dominios.

El proyecto comenzó como un framework de validación SQL con PostgreSQL, pgTAP y pg_prove y evolucionó hacia una plataforma completa de gestión de seguridad, riesgo, cumplimiento, auditoría y analítica ejecutiva.

Actualmente el proyecto se encuentra dividido en dos capas principales:

- Database Platform (V001–V450)
- Application Platform (API001+)

---

# Estado Actual

## Versión actual

v8.28-closure-validations-integration

## Estado general

✅ PASS  
✅ Operativo  
✅ CI/CD estable  
✅ API funcionando  
✅ Swagger disponible  
✅ PostgreSQL integrado

## Última migración SQL

V450

## Último hito API

API145–API148

Closure Validations

## Última actualización

2026

---

# Application Platform

## Estado

API001–API148

✅ Completado

## Tecnologías

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- Pydantic

---

# FastAPI Foundation

Actualmente la aplicación dispone de:

✅ Runtime Python  
✅ FastAPI  
✅ Uvicorn  
✅ Swagger  
✅ OpenAPI  
✅ Routing Foundation  
✅ SQLAlchemy  
✅ PostgreSQL Integration

---

# Endpoints Disponibles

## Foundation

- GET /health
- GET /risk
- GET /compliance
- GET /audit
- GET /dashboard

## Identity & Access Management

- GET /users
- GET /roles
- GET /permissions
- GET /role-permissions
- GET /user-permissions

## Authentication

- GET /sessions
- GET /login-events
- GET /password-policies
- GET /mfa-methods

## Security Operations

- GET /security-incidents
- GET /incident-responses

## Threat Intelligence

- GET /threat-classifications

## Security Analytics

- GET /security-metrics

## Security Governance

- GET /security-controls
- GET /control-effectiveness
- GET /control-tests

## Compliance

- GET /security-policies
- GET /policy-exceptions
- GET /compliance-metrics
- GET /compliance-scoring-model

## Audit

- GET /audit-events
- GET /audit-evidence
- GET /audit-findings

## Remediation

- GET /finding-remediations
- GET /remediation-plans
- GET /remediation-tasks
- GET /remediation-tracking
- GET /remediation-closures
- GET /closure-validations

---

# Capacidades GRC Implementadas

## Identity & Access Management

- Users
- Roles
- Permissions
- User Permissions
- Role Permissions
- Sessions
- Login Events
- Password Policies
- MFA Methods

## Security

### Security Operations

- Security Incidents
- Incident Responses

### Threat Intelligence

- Threat Classifications

### Security Analytics

- Security Metrics

### Governance

- Security Controls
- Control Effectiveness
- Control Tests

## Compliance

- Security Policies
- Policy Exceptions
- Compliance Metrics
- Compliance Scoring Model

## Audit

### Audit Events

- Audit Events

### Audit Evidence

- Audit Evidence

### Audit Findings

- Audit Findings

## Remediation Management

- Finding Remediations
- Remediation Plans
- Remediation Tasks
- Remediation Tracking
- Remediation Closures
- Closure Validations

---

# Estado Actual del Desarrollo API

## APIs completadas y validadas

API028–API148 ✅

### IAM

- Users
- Roles
- Permissions
- Role Permissions
- User Permissions
- Sessions
- Login Events
- Password Policies
- MFA Methods

### Security

- Security Incidents
- Incident Responses
- Threat Classifications
- Security Metrics
- Security Controls
- Control Effectiveness
- Control Tests

### Compliance

- Security Policies
- Policy Exceptions
- Compliance Metrics
- Compliance Scoring Model

### Audit

- Audit Events
- Audit Evidence
- Audit Findings

### Remediation

- Finding Remediations
- Remediation Plans
- Remediation Tasks
- Remediation Tracking
- Remediation Closures
- Closure Validations

---

# Roadmap

## Estado actual

API028–API148 ✅

## En progreso

API149–API152

Validation Approvals

## Próximas entidades detectadas

- Validation Approvals
- Audit Readiness
- Audit Readiness Model
- Evidence Reviews

---

# Estado General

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
✅ Remediation Platform  
✅ Analytics Engines  
✅ V450  
✅ Python  
✅ FastAPI  
✅ Swagger  
✅ API001–API148  
✅ PASS

---

# Objetivo

Construir una plataforma GRC completa que integre:

- Governance
- Risk
- Compliance
- Audit
- Security
- Analytics
- APIs
- Executive Reporting

sobre una arquitectura moderna basada en PostgreSQL y FastAPI.