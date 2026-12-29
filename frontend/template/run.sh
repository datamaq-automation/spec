#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# run.sh — Orquestador de Entorno y Tareas del Frontend (Vue 3 + Vite + TS)
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

ensure_node_modules() {
    if [[ ! -d "node_modules" ]]; then
        echo "📦 Instalando dependencias npm..."
        npm install
    fi
}

COMMAND="${1:-help}"

case "$COMMAND" in
    dev)
        ensure_node_modules
        echo "🚀 Iniciando servidor de desarrollo Vite..."
        exec npm run dev -- "${@:2}"
        ;;
    build)
        ensure_node_modules
        echo "🏗️  Compilando tipos y bundle de producción..."
        exec npm run build
        ;;
    test)
        ensure_node_modules
        echo "🧪 Ejecutando suite de pruebas unitarias..."
        exec npm run test:unit -- "${@:2}"
        ;;
    gauntlet)
        echo "🛡️  Ejecutando Guantelete de Restricciones Arquitectónicas..."
        exec node scripts/test_architecture.mjs
        ;;
    audit)
        echo "🧹 Ejecutando auditorías determinísticas (God Components & Clean Design)..."
        node scripts/test_god_components.mjs --strict
        node scripts/test_clean_design.mjs --strict
        ;;
    lint)
        ensure_node_modules
        echo "🔍 Verificando linter, tipos y formato..."
        npm run lint
        npm run type-check
        npm run format:check
        ;;
    format)
        ensure_node_modules
        echo "✨ Aplicando formato automático con Prettier..."
        exec npm run format
        ;;
    install)
        echo "📥 Instalando dependencias npm..."
        exec npm install
        ;;
    help|--help|-h)
        echo ""
        echo "Uso: ./run.sh [COMANDO] [OPCIONES]"
        echo ""
        echo "Comandos disponibles:"
        echo "  dev       : Levanta el servidor de desarrollo Vite"
        echo "  build     : Ejecuta vue-tsc y vite build"
        echo "  test      : Ejecuta las pruebas unitarias con Vitest"
        echo "  gauntlet  : Ejecuta el Guantelete de Restricciones (test_architecture.mjs)"
        echo "  audit     : Ejecuta auditorías estrictas de God Components y Clean Design"
        echo "  lint      : Comprueba ESLint, type-check (vue-tsc) y Prettier"
        echo "  format    : Formatea el código con Prettier"
        echo "  install   : Instala las dependencias npm"
        echo "  help      : Muestra esta ayuda"
        echo ""
        ;;
    *)
        echo "❌ Comando desconocido: $COMMAND"
        echo "Ejecute ./run.sh help para ver los comandos disponibles."
        exit 1
        ;;
esac
