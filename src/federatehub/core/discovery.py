from pathlib import Path; import json, yaml

class PeerDiscovery:
    def discover(self, path: Path) -> dict:
        peers = []
        config_file = None
        for fname in ["federation.yaml", "federation.yml"]:
            if (path / fname).exists():
                config_file = path / fname
                break
        if config_file and config_file.suffix in (".yaml", ".yml"):
            try:
                config = yaml.safe_load(config_file.read_text())
                svc = config.get("service", {})
                peers.append({"name": svc.get("name", "unknown"), "protocol": svc.get("protocol", "activitypub"), "port": svc.get("port", 8080), "status": "registered"})
            except: pass
        return {"peers": peers, "total": len(peers), "discovery_enabled": True}
