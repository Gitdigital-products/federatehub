from pathlib import Path

class FederationComplianceCheck:
    def check(self, path: Path) -> dict:
        checks = []
        has_config = (path / ".federatehub" / "compliance.json").exists()
        checks.append({"standard": "DATA-SOVEREIGNTY", "name": "Data Sovereignty", "passed": has_config, "detail": "Compliance config found" if has_config else "No compliance config"})
        has_license = any(f.name.startswith("LICENSE") for f in path.iterdir() if f.is_file())
        checks.append({"standard": "OPEN-SOURCE", "name": "Open Source License", "passed": has_license, "detail": "License found" if has_license else "No license"})
        has_security = any(f.name == "SECURITY.md" for f in path.iterdir() if f.is_file())
        checks.append({"standard": "SECURITY", "name": "Security Policy", "passed": has_security, "detail": "Security policy found" if has_security else "No security policy"})
        has_governance = any(f.name == "GOVERNANCE.md" for f in path.iterdir() if f.is_file())
        checks.append({"standard": "GOVERNANCE", "name": "Governance", "passed": has_governance, "detail": "Governance found" if has_governance else "No governance"})
        has_federation_config = any(f.name in ("federation.yaml","federation.yml") for f in path.iterdir() if f.is_file())
        checks.append({"standard": "FEDERATION", "name": "Federation Config", "passed": has_federation_config, "detail": "Federation config found" if has_federation_config else "No federation config"})
        has_privacy = any(f.name == "PRIVACY.md" for f in path.iterdir() if f.is_file())
        checks.append({"standard": "PRIVACY", "name": "Privacy Policy", "passed": has_privacy, "detail": "Privacy policy found" if has_privacy else "No privacy policy (recommended)"})
        has_code = any(f.suffix == ".py" for f in path.rglob("*") if f.is_file() and ".venv" not in str(f))
        checks.append({"standard": "FEDERATION", "name": "Source Code", "passed": has_code, "detail": "Code available" if has_code else "No code"})
        required_passed = all(c["passed"] for c in checks if c["standard"] in ("DATA-SOVEREIGNTY", "SECURITY", "GOVERNANCE"))
        return {"checks": checks, "passed": required_passed, "total": len(checks), "passed_count": sum(1 for c in checks if c["passed"])}
