from pathlib import Path; from federatehub.core.discovery import PeerDiscovery

def test_discover_peers(federated_project):
    r = PeerDiscovery().discover(federated_project)
    assert r["discovery_enabled"] is True

def test_discover_empty(incomplete_project):
    r = PeerDiscovery().discover(incomplete_project)
    assert r["total"] == 0
