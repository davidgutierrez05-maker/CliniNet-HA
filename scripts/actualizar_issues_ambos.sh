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

# Actualiza las Issues abiertas con prefijo [T
gh issue list --repo "$REPO" --state open --limit 100 --json number,title,body \
  -q '.[] | select(.title | startswith("[T")) | @base64' | while read -r row; do
  _jq() { echo "$row" | base64 --decode | jq -r "$1"; }
  num="$(_jq '.number')"
  body="$(_jq '.body')"

  new_body="$(echo "$body" | sed \
    -e 's/\*\*Responsable:\*\* David Gutiérrez Salinas (Apoyo: Alejandro Gómez Romero)/\*\*Responsables:\*\* Ambos (David Gutiérrez Salinas y Alejandro Gómez Romero)/g' \
    -e 's/\*\*Responsable:\*\* Alejandro Gómez Romero (Apoyo: David Gutiérrez Salinas)/\*\*Responsables:\*\* Ambos (David Gutiérrez Salinas y Alejandro Gómez Romero)/g')"

  gh issue edit "$num" --repo "$REPO" --add-label "Equipo: Ambos" --body "$new_body" >/dev/null
  echo "  -> Issue #$num actualizada (Equipo: Ambos)"
done

echo "¡Listo! Todas las Issues reflejan ahora trabajo conjunto (Ambos)."
