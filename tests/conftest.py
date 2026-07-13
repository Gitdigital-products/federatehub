from pathlib import Path; import json, pytest

@pytest.fixture
def federated_project(tmp_path):
    p = tmp_path / "my-fed"; p.mkdir()
    (p / "README.md").write_text("# Federated Service\n")
    (p / "LICENSE").write_text("Apache-2.0")
    (p / "SECURITY.md").write_text("# Security\n")
    (p / "GOVERNANCE.md").write_text("# Governance\n")
    (p / "federation.yaml").write_text("service:\n  name: test\n  protocol: activitypub\n")
    (p / "app.py").write_text("print('federation')\n")
    compliance_dir = p / ".federatehub"; compliance_dir.mkdir()
    (compliance_dir / "compliance.json").write_text(json.dumps({"compliance_baked_in": True}))
    return p

@pytest.fixture
def incomplete_project(tmp_path):
    p = tmp_path / "incomplete"; p.mkdir()
    return p
