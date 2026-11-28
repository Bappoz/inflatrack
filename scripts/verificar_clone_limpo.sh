#!/usr/bin/env bash
# Valida um clone limpo do InflaTrack sem precisar de credenciais externas ou Docker rodando.
# Uso:
#   ./scripts/verificar_clone_limpo.sh
#   ./scripts/verificar_clone_limpo.sh --pular-frontend

set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PULAR_FRONTEND=0

for arg in "$@"; do
  case "$arg" in
    --pular-frontend) PULAR_FRONTEND=1 ;;
    -h|--help)
      echo "Uso: $0 [--pular-frontend]"
      exit 0
      ;;
    *)
      echo "Opção desconhecida: $arg" >&2
      exit 2
      ;;
  esac
done

etapa() {
  printf '\n==> %s\n' "$1"
}

exigir_comando() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "Erro: comando obrigatório não encontrado no PATH: $1" >&2
    exit 1
  fi
}

cd "$RAIZ"

etapa "1/7 Verificando ferramentas básicas"
exigir_comando uv
if [[ "$PULAR_FRONTEND" -eq 0 ]]; then
  exigir_comando node
  exigir_comando npm
fi

etapa "2/7 Sincronizando ambiente Python (uv sync --all-groups --group docs)"
uv sync --all-groups --group docs

etapa "3/7 Rodando lint (ruff check)"
uv run ruff check src/ orchestration/ web/backend/ tests/

etapa "4/7 Validando projeto dbt (dbt parse --quiet)"
uv run dbt parse --quiet

etapa "5/7 Rodando testes unitários, de orquestração e do backend web"
uv run pytest tests/unit tests/orchestration -q
uv run --with-requirements web/backend/requirements.txt --with pytest pytest web/backend/tests -q

etapa "6/7 Validando build estrito da documentação (mkdocs build --strict)"
uv run --group docs mkdocs build --strict

if [[ "$PULAR_FRONTEND" -eq 0 ]]; then
  etapa "7/7 Validando frontend (next typegen, tsc, eslint e next build)"
  (
    cd "$RAIZ/web/frontend"
    if [[ ! -d node_modules ]]; then
      npm ci
    fi
    npx next typegen
    npx tsc --noEmit
    npm run lint
    npm run build
  )
else
  etapa "7/7 Frontend pulado (--pular-frontend)"
fi

printf '\nTudo certo: clone limpo validado com sucesso.\n'
