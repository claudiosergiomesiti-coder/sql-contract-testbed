from fastapi import FastAPI
 
from app.routers import (
    access_review_campaigns,
    access_review_items, 
    control_scoring_model,
    dashboard_snapshots,
    executive_kpi_model,
    executive_metrics,
    sod_rules,
    sod_violations,
    audit,
    audit_events,
    audit_evidence,
    exception_approvals,
    exception_requests,
    audit_findings,
    audit_readiness,
    closure_validations,
    compliance,
    compliance_metrics,
    compliance_scoring_model,
    control_effectiveness,
    control_tests,
    dashboard,
    database,
    evidence_reviews,
    finding_remediations,
    health,
    incident_responses,
    login_events,
    mfa_methods,
    password_policies,
    permissions,
    policy_exceptions,
    readiness_reviews,
    remediation_closures,
    remediation_plans,
    remediation_tasks,
    remediation_tracking,
    risk_assessments,
    risk_escalations,
    risk_mitigations,
    risk_owners,
    risk_register,
    risk_reviews,
    risk_scoring_model,
    role_permissions,
    security_controls,
    security_incidents,
    security_metrics,
    security_policies,
    user_permissions,
    sessions,
    threat_classifications,
    validation_approvals,
    risk,
    roles,
    users
)
 
app = FastAPI(
    title="SQL Contract Testbed API",
    version="8.1.0"
)
 
app.include_router(health.router)
 
app.include_router(risk.router)
 
app.include_router(compliance.router)
 
app.include_router(audit.router)
 
app.include_router(dashboard.router)
 
app.include_router(users.router)
 
app.include_router(roles.router)
 
app.include_router(permissions.router)

app.include_router(role_permissions.router)

app.include_router(user_permissions.router)

app.include_router(sessions.router)

app.include_router(login_events.router)

app.include_router(password_policies.router)

app.include_router(mfa_methods.router)

app.include_router(security_incidents.router)

app.include_router(incident_responses.router)

app.include_router(threat_classifications.router)

app.include_router(security_metrics.router)

app.include_router(security_controls.router)

app.include_router(control_effectiveness.router)

app.include_router(control_tests.router)

app.include_router(policy_exceptions.router)

app.include_router(security_policies.router)

app.include_router(compliance_metrics.router)

app.include_router(compliance_scoring_model.router)

app.include_router(audit_events.router)

app.include_router(audit_evidence.router)

app.include_router(audit_findings.router)

app.include_router(finding_remediations.router)

app.include_router(remediation_plans.router)

app.include_router(remediation_tasks.router)

app.include_router(remediation_tracking.router)

app.include_router(remediation_closures.router)

app.include_router(closure_validations.router)

app.include_router(validation_approvals.router)

app.include_router(audit_readiness.router)

app.include_router(readiness_reviews.router)

app.include_router(evidence_reviews.router)

app.include_router(risk_register.router)

app.include_router(risk_assessments.router)

app.include_router(risk_reviews.router)

app.include_router(risk_owners.router)

app.include_router(risk_mitigations.router)

app.include_router(risk_escalations.router)

app.include_router(risk_scoring_model.router)

app.include_router(access_review_campaigns.router)

app.include_router(access_review_items.router)

app.include_router(exception_requests.router)

app.include_router(exception_approvals.router)

app.include_router(sod_rules.router)

app.include_router(sod_violations.router)

app.include_router(control_scoring_model.router)

app.include_router(executive_metrics.router)

app.include_router(executive_kpi_model.router)

app.include_router(dashboard_snapshots.router)


app.include_router(database.router)
 
 
@app.get("/")
def root():
    return {
        "status": "ok",
        "application": "sql-contract-testbed"
    }