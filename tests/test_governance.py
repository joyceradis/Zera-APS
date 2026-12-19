"""Mechanical checks of project boundaries; not a security audit or clinical approval."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def contents(name):
    return (ROOT / name).read_text(encoding="utf-8")

for name in ("README.md", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md",
             "docs/GOVERNANCA.md", "docs/DECISOES.md", "docs/ROADMAP.md",
             "docs/PLANEJAMENTO-APS-2027.md", "data/planejamento-aps-2027.json",
             "data/fontes-monitoradas.json", ".github/pull_request_template.md",
             ".github/ISSUE_TEMPLATE/technical.md"):
    assert (ROOT / name).is_file(), f"Missing governance file: {name}"

clinical = json.loads(contents("data/regras-aps-2026.json"))
rules = [r for card in clinical["cards"] for r in card["rules"]]
for rule in rules:
    for key in ("source", "methodology_source", "methodology_section", "reviewed_on", "verification"):
        assert str(rule.get(key, "")).strip(), f"Missing provenance {rule.get('id')}: {key}"
    for key in ("source", "methodology_source"):
        assert rule[key].startswith("https://"), f"Expected HTTPS provenance {rule['id']}: {key}"

# Non-clinical planning data must never be loaded by the static clinical interface.
for name in ("consulta.html", "app.js", "index.html", "landing.js", "data/regras.js"):
    src = contents(name)
    for forbidden in ("planejamento-aps-2027.json", "fontes-monitoradas.json", "check_normative_sources.py"):
        assert forbidden not in src, f"Planning/watch data leaked into UI: {name}"

# Local documentation links in newly maintained public docs.
for name in ("README.md", "CONTRIBUTING.md", "SECURITY.md", "docs/GOVERNANCA.md", "docs/DECISOES.md", "docs/ROADMAP.md"):
    for url in re.findall(r"\]\(([^()\s]+)\)", contents(name)):
        if "://" in url or url.startswith("#"):
            continue
        file = (ROOT / name).parent / url.split("#", 1)[0]
        assert file.resolve().is_relative_to(ROOT) and file.exists(), f"{name}: link missing {url}"

for name in ("quality.yml", "interface.yml", "normative-watch.yml"):
    workflow = contents(".github/workflows/" + name)
    assert re.search(r"^permissions:\s*\n\s+contents:\s+read\s*$", workflow, re.M), f"Explicit read permissions required: {name}"
    assert "pull_request_target" not in workflow and "self-hosted" not in workflow
    assert not re.search(r"\$\{\{\s*secrets\.", workflow), f"Unexpected secret use: {name}"
    assert "persist-credentials: false" in workflow
    assert "runs-on: ubuntu-24.04" in workflow

def risky_name(path):
    parts = Path(path).parts
    name = parts[-1].lower()
    if any(p.lower() in {"private", "secrets", "patient-data", "dados-pacientes", "restrito"} for p in parts[:-1]):
        return True
    if name == ".env" or name.startswith(".env.") and not name.endswith((".example", ".sample", ".template")):
        return True
    return name.endswith((".pem", ".key", ".p12", ".pfx", ".sqlite", ".sqlite3", ".db", ".sqlite-wal", ".sqlite-shm", ".db-wal", ".db-shm"))

# Current Git tree only: this guard does not scan history or detect all private data.
if (ROOT / ".git").exists():
    tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"]).decode("utf-8").split("\0")
    risky = [p for p in tracked if p and risky_name(p)]
    assert not risky, f"Review suspicious tracked filenames (do not publish): {risky}"
else:
    print("NOTE: no .git metadata; tracked-filename gate runs in CI.")
assert risky_name("private/notes.md") and risky_name("data/example.sqlite3") and risky_name(".env.local")
assert not risky_name(".env.example") and not risky_name("data/regras-aps-2026.json")
print(f"OK: public governance, clinical provenance for {len(rules)} rules, document links, workflow boundaries and filename guard")
