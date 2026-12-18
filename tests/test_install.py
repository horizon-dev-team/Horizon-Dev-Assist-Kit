"""Smoke test installation, repeatability, conflict protection and Windows line endings."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]

class InstallerTests(unittest.TestCase):
    def test_install(self):
        with tempfile.TemporaryDirectory() as temp:
            checkout = Path(temp)
            (checkout / "_horizon").mkdir()
            (checkout / "tgstation.dme").touch()
            cmd = [sys.executable, str(KIT / "install.py"), str(checkout)]
            subprocess.run(cmd, check=True, capture_output=True)
            subprocess.run(cmd + ["--check"], check=True, capture_output=True)
            subprocess.run(cmd, check=True, capture_output=True)
            rules = checkout / "AGENTS.md"
            original = rules.read_bytes()
            rules.write_bytes(original.replace(b"\n", b"\r\n"))
            subprocess.run(cmd + ["--check"], check=True, capture_output=True)
            # Migration removes unchanged legacy kit entries, not custom files.
            import json, hashlib
            manifest = checkout / ".horizon-dev-assist-kit.json"
            old = json.loads(manifest.read_text())
            legacy = checkout / "CLAUDE.md"
            legacy.write_bytes(b"old managed content")
            old["CLAUDE.md"] = hashlib.sha256(legacy.read_bytes()).hexdigest()
            custom = checkout / ".cursor/rules/horizon.mdc"
            custom.parent.mkdir(parents=True)
            custom.write_bytes(b"user content")
            old[".cursor/rules/horizon.mdc"] = hashlib.sha256(b"old managed content").hexdigest()
            legacy_manifest = checkout / ".horizon-ai-kit.json"
            manifest.unlink()
            legacy_manifest.write_text(json.dumps(old))
            previous_check = subprocess.run(cmd + ["--check"], capture_output=True)
            self.assertNotEqual(previous_check.returncode, 0)
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertFalse(legacy.exists())
            self.assertEqual(custom.read_bytes(), b"user content")
            self.assertEqual(len(list((checkout / ".agents/skills").glob("*/SKILL.md"))), 6)
            self.assertFalse((checkout / ".claude").exists())
            subprocess.run(cmd + ["--check"], check=True, capture_output=True)
            rules.write_bytes(original + b"\nlocal changes\n")
            result = subprocess.run(cmd, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b"Refusing to overwrite", result.stderr)
            self.assertTrue(rules.read_bytes().endswith(b"local changes\n"))

if __name__ == "__main__":
    unittest.main()
