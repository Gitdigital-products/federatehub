from pathlib import Path; from federatehub.compliance.audit import FederationAuditor

def test_audit_project(federated_project):
    r = FederationAuditor().audit(federated_project)
    assert r["total_findings"] > 0
    assert "audited_at" in r

def test_audit_empty(tmp_path):
    r = FederationAuditor().audit(tmp_path)
    assert isinstance(r["recommendations"], list)
