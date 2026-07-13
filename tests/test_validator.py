from pathlib import Path; from federatehub.core.validator import FederationValidator

def test_validate_compliant(federated_project):
    r = FederationValidator().validate(federated_project)
    assert r["passed"] is True

def test_validate_incomplete(incomplete_project):
    r = FederationValidator().validate(incomplete_project)
    assert r["passed"] is False

def test_validate_has_compliance(federated_project):
    r = FederationValidator().validate(federated_project)
    compliance = [c for c in r["checks"] if "compliance" in c["name"].lower()]
    assert any(c["passed"] for c in compliance)
