import sys, json, argparse; from pathlib import Path; from federatehub import __version__

def build_parser():
    p = argparse.ArgumentParser(prog="federatehub", description="FederateHub - Decentralized Services Platform")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("init", help="Initialize federated project").add_argument("name")
    sub.add_parser("validate", help="Validate federation config").add_argument("path", nargs="?", default=".")
    sub.add_parser("discover", help="Discover federation peers").add_argument("path", nargs="?", default=".")
    sub.add_parser("compliance", help="Check compliance").add_argument("path", nargs="?", default=".")
    sub.add_parser("audit", help="Audit federation setup").add_argument("path", nargs="?", default=".")
    return p

def main(argv=None):
    args = build_parser().parse_args(argv)
    if not args.command:
        build_parser().print_help(); return 0
    if args.command == "init":
        from federatehub.core.project import FederatedProject
        print(json.dumps(FederatedProject().create(args.name), indent=2)); return 0
    elif args.command == "validate":
        from federatehub.core.validator import FederationValidator
        r = FederationValidator().validate(Path(args.path))
        [print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['name']}: {c['detail']}") for c in r["checks"]]
        return 0 if r["passed"] else 1
    elif args.command == "discover":
        from federatehub.core.discovery import PeerDiscovery
        print(json.dumps(PeerDiscovery().discover(Path(args.path)), indent=2)); return 0
    elif args.command == "compliance":
        from federatehub.compliance.fed_check import FederationComplianceCheck
        r = FederationComplianceCheck().check(Path(args.path))
        [print(f"  [{'PASS' if c['passed'] else 'FAIL'}] {c['standard']}: {c['detail']}") for c in r["checks"]]
        return 0 if r["passed"] else 1
    elif args.command == "audit":
        from federatehub.compliance.audit import FederationAuditor
        print(json.dumps(FederationAuditor().audit(Path(args.path)), indent=2)); return 0

if __name__ == "__main__":
    sys.exit(main())
