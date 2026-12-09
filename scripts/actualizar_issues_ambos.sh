#!/usr/bin/env bash
set -euo pipefail

# Actualiza en GitHub las Issues ya existentes para reflejar que TODAS las tareas
# se realizan conjuntamente entre David Gutiérrez y Alejandro Gómez ("Equipo: Ambos"),
# tal como indica la sección 6 del Anteproyecto CliniNet HA.

if ! command -v gh >/dev/null 2>&1 || ! gh auth status >/dev/null 2>&1; then
  echo "Error: necesitas tener 'gh' instalado y autenticado ('gh auth login')."
  exit 1
fi

REPO="$(gh repo view --json nameWithOwner -q .nameWithOwner)"
echo "Actualizando Issues en $REPO a ejecución conjunta (Ambos)..."

gh label create "Equipo: Ambos" --repo "$REPO" --color "1b7f37" --description "Ejecución conjunta David y Alejandro" --force >/dev/null
gh label delete "Lead: David" --repo "$REPO" --yes >/dev/null 2>&1 || true
gh label delete "Lead: Alejandro" --repo "$REPO" --yes >/dev/null 2>&1 || true

python3 - "$REPO" <<'PYEOF'
import json
import re
import subprocess
import sys

repo = sys.argv[1]
raw = subprocess.check_output(
    ["gh", "issue", "list", "--repo", repo, "--state", "open", "--limit", "100", "--json", "number,title,body"],
    text=True,
)
issues = json.loads(raw)

for issue in issues:
    title = issue.get("title", "")
    if not title.startswith("[T"):
        continue
    num = str(issue["number"])
    body = issue.get("body", "")
    new_body = re.sub(
        r"\*\*Responsable:\*\*.*",
        "**Responsables:** Ambos (David Gutiérrez Salinas y Alejandro Gómez Romero)",
        body,
    )
    subprocess.check_call(
        ["gh", "issue", "edit", num, "--repo", repo, "--add-label", "Equipo: Ambos", "--body", new_body],
        stdout=subprocess.DEVNULL,
    )
    print(f"  -> Issue #{num} actualizada (Equipo: Ambos)")
PYEOF

echo "¡Listo! Todas las Issues reflejan ahora trabajo conjunto (Ambos)."
