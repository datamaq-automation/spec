#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# scripts/ci.sh — Pipeline de Verificación Continua del Template Frontend
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "🛡️  [1/3] Ejecutando test_architecture.mjs..."
node scripts/test_architecture.mjs

echo "🔎 [2/3] Ejecutando test_god_components.mjs --strict..."
node scripts/test_god_components.mjs --strict

echo "🧹 [3/3] Ejecutando test_clean_design.mjs --strict..."
node scripts/test_clean_design.mjs --strict

if [[ -d "node_modules" ]]; then
    echo "📦 node_modules detectado: ejecutando verificaciones npm..."
    npm run lint
    npm run type-check
    npm run format:check
    npm run test:unit
else
    echo "ℹ️  node_modules/ no encontrado; omitiendo lint, type-check, format:check y test:unit."
fi
