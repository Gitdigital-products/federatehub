from pathlib import Path; import json

class FederationValidator:
    def validate(self, path: Path) -> dict:
        checks = []
        has_config = any(f.name in ("federation.yaml", "federation.yml", "federation.json") for f in path.iterdir() if f.is_file())
        checks.append({"name": "Federation config", "passed": has_config, "detail": "Config found" if has_config else "No federation config"})
        has_readme = any(f.name.startswith("README") for f in path.iterdir() if f.is_file())
        checks.append({"name": "Documentation", "passed": has_readme, "detail": "README found" if has_readme else "No README"})
        has_license = any(f.name.startswith("LICENSE") for f in path.iterdir() if f.is_file())
        checks.append({"name": "License", "passed": has_license, "detail": "License found" if has_license else "No license"})
        has_compliance = (path / ".federatehub" / "compliance.json").exists()
        checks.append({"name": "Compliance config", "passed": has_compliance, "detail": "Compliance config found" if has_compliance else "No compliance config"})
        has_code = any(f.suffix == ".py" for f in path.rglob("*") if f.is_file() and ".venv" not in str(f))
        checks.append({"name": "Source code", "passed": has_code, "detail": "Code found" if has_code else "No source code"})
        has_security = any(f.name == "SECURITY.md" for f in path.iterdir() if f.is_file())
        checks.append({"name": "Security policy", "passed": has_security, "detail": "Security policy found" if has_security else "No security policy"})
        return {"checks": checks, "passed": all(c["passed"] for c in checks), "total": len(checks), "passed_count": sum(1 for c in checks if c["passed"])}
