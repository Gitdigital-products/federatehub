from pathlib import Path; from federatehub.compliance.fed_check import FederationComplianceCheck

def test_compliance_check(federated_project):
    r = FederationComplianceCheck().check(federated_project)
    assert r["passed"] is True

def test_compliance_incomplete(incomplete_project):
    r = FederationComplianceCheck().check(incomplete_project)
    assert r["passed"] is False

def test_compliance_total(federated_project):
    r = FederationComplianceCheck().check(federated_project)
    assert r["total"] == 7
