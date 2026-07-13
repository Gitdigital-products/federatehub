from pathlib import Path; import json
from datetime import datetime, timezone

class FederationAuditor:
    def audit(self, path: Path) -> dict:
        findings = []
        recommendations = []
        config_files = [f for f in path.iterdir() if f.is_file() and f.name.endswith((".yaml",".yml",".json"))]
        for cfg in config_files:
            try:
                content = cfg.read_text()
                if "federation" in content.lower():
                    findings.append({"type": "config", "file": cfg.name, "detail": "Federation configuration found"})
                if "protocol" in content.lower():
                    recommendations.append({"type": "protocol", "detail": "Document supported protocols and versions"})
            except: pass
        has_compliance = (path / ".federatehub" / "compliance.json").exists()
        if has_compliance:
            findings.append({"type": "compliance", "detail": "Compliance configuration present"})
        if not any(f.name == "SECURITY.md" for f in path.iterdir() if f.is_file()):
            recommendations.append({"type": "security", "detail": "Add SECURITY.md for vulnerability reporting"})
        return {"findings": findings, "recommendations": recommendations, "total_findings": len(findings), "total_recommendations": len(recommendations), "audited_at": datetime.now(timezone.utc).isoformat()}
