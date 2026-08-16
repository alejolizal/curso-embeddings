#!/usr/bin/env bash
# Carga las variables de .env y ejecuta la aplicación.
# Uso: ./scripts/run.sh

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$PROJECT_ROOT/.env"
PYTHON="$PROJECT_ROOT/../.venv/bin/python"

if [ ! -f "$ENV_FILE" ]; then
    echo "Error: no se encuentra $ENV_FILE" >&2
    exit 1
fi

# Exporta automáticamente todas las variables definidas en .env
set -a
# shellcheck disable=SC1090
source "$ENV_FILE"
set +a

if [ -z "${EMBEDDING_API_KEY:-}" ]; then
    echo "Error: EMBEDDING_API_KEY no está definida en .env" >&2
    exit 1
fi

echo "Variables de .env cargadas. Ejecutando la aplicación..."
exec "$PYTHON" "$PROJECT_ROOT/src/main.py" "$@"
