#!/usr/bin/env python3
"""Install project-local skills and rules into a Horizon-Core checkout. No network access."""
import argparse
import hashlib
import json
from pathlib import Path

KIT = Path(__file__).resolve().parent
MANIFEST = Path(".horizon-dev-assist-kit.json")
LEGACY_MANIFEST = Path(".horizon-ai-kit.json")

def digest(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()

def files():
    result = {
        Path("AGENTS.md"): (KIT / "rules/AGENTS.md").read_bytes(),
        Path("docs/agent-kit/LICENSE"): (KIT / "LICENSE").read_bytes(),
        Path("docs/agent-kit/NOTICE.md"): (KIT / "NOTICE.md").read_bytes(),
        Path("docs/agent-kit/LICENSE-MIT-original"): (KIT / "LICENSE-MIT-original").read_bytes(),
    }
    for path in sorted((KIT / "skills").rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            rel = path.relative_to(KIT / "skills")
            result[Path(".agents/skills") / rel] = path.read_bytes()
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--check", action="store_true", help="compare installed snapshot without writing")
    args = parser.parse_args()
    root = args.checkout.resolve()
    if not (root / "tgstation.dme").is_file() or not (root / "_horizon").is_dir():
        parser.error("not a Horizon-Core checkout")
    manifest = root / MANIFEST
    previous = manifest if manifest.exists() else root / LEGACY_MANIFEST
    old = json.loads(previous.read_text(encoding="utf-8")) if previous.exists() else {}
    desired = files()
    planned = {str(p.as_posix()): digest(data) for p, data in desired.items()}
    for p in desired:
        target = root / p
        if not target.resolve().is_relative_to(root):
            parser.error(f"path escapes checkout: {p}")
    legacy = {key: value for key, value in old.items() if key == "CLAUDE.md" or key == ".cursor/rules/horizon.mdc" or (key.startswith(".claude/skills/") and len(Path(key).parts) == 4 and Path(key).name == "SKILL.md" and ".." not in Path(key).parts)}
    if args.check:
        drift = [str(p) for p,data in desired.items() if not (root/p).is_file() or digest((root/p).read_bytes()) != digest(data)]
        if drift or old != planned or not manifest.is_file():
            parser.exit(1, "Missing or out-of-date: " + ", ".join(drift or [str(MANIFEST)]) + "\n")
        print(f"Verified {len(desired)} installed files.")
        return
    conflicts = []
    for p,data in desired.items():
        target = root / p
        if target.exists() and (not target.is_file() or digest(target.read_bytes()) not in (digest(data), old.get(p.as_posix()))):
            conflicts.append(str(p))
    if conflicts:
        parser.exit(1, "Refusing to overwrite local changes: " + ", ".join(conflicts) + "\n")
    for p,data in desired.items():
        target = root / p
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    # Migrate previous kit installations: only remove known legacy integrations
    # if they are unchanged since installation. Never delete user edits.
    for key, expected in legacy.items():
        target = root / key
        if target.is_file() and target.resolve().is_relative_to(root):
            if digest(target.read_bytes()) == expected and not target.is_symlink():
                target.unlink()
            else:
                print(f"Preserved modified legacy integration: {key}; review manually.")
    # Other obsolete files are not removed automatically.
    manifest.write_text(json.dumps(planned, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Installed {len(desired)} files in {root}. These files are local; do not commit them.")

if __name__ == "__main__":
    main()
