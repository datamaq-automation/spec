#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# run.sh — Orquestador de Tareas del Firmware (Arduino / Clean Arch)
# ==============================================================================

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

JOBS="${JOBS:-2}"
PIO="$(command -v pio || echo "$HOME/.platformio/penv/bin/pio")"

ensure_pio() {
    if [[ ! -x "$PIO" ]]; then
        echo "❌ PlatformIO no está instalado. Vea https://docs.platformio.org/en/latest/core/installation/" >&2
        exit 1
    fi
}

require_port() {
    if [[ -z "${1:-}" ]]; then
        echo "❌ Indique el puerto serie explícitamente, ej.: ./run.sh $COMMAND /dev/ttyUSB0" >&2
        exit 1
    fi
}

COMMAND="${1:-help}"

case "$COMMAND" in
    test)
        ensure_pio
        echo "🧪 Compilando y ejecutando las pruebas en la PC (sin placa)..."
        exec "$PIO" test -e native "${@:2}"
        ;;
    gauntlet)
        echo "🛡️  Ejecutando Guantelete de Restricciones Arquitectónicas..."
        exec python3 scripts/test_architecture.py
        ;;
    audit)
        echo "🧹 Ejecutando auditorías determinísticas (Clean Design & God Components)..."
        python3 scripts/test_clean_design.py --strict
        python3 scripts/test_god_components.py --strict
        ;;
    format)
        find src lib test \( -name '*.cpp' -o -name '*.hpp' \) -exec clang-format -i {} +
        ;;
    lint)
        find src lib test \( -name '*.cpp' -o -name '*.hpp' \) \
            -exec clang-format --dry-run --Werror {} +
        find lib/domain lib/application lib/adapters -name '*.cpp' -exec clang-tidy --quiet {} -- \
            -std=c++17 -Ilib/domain/include -Ilib/application/include -Ilib/adapters/include \;
        ;;
    build)
        ensure_pio
        exec "$PIO" run -j "$JOBS"
        ;;
    flash)
        ensure_pio
        require_port "${2:-}"
        exec "$PIO" run -j "$JOBS" -t upload -t monitor --upload-port "$2" --monitor-port "$2"
        ;;
    monitor)
        ensure_pio
        require_port "${2:-}"
        exec "$PIO" device monitor --port "$2"
        ;;
    help|--help|-h)
        echo ""
        echo "Uso: ./run.sh [COMANDO] [OPCIONES]"
        echo ""
        echo "Sin placa:"
        echo "  test            : Compila domain, application y adapters para la PC y corre las pruebas"
        echo "  gauntlet        : Ejecuta el Guantelete de Restricciones (test_architecture.py)"
        echo "  audit           : Ejecuta auditorías de código muerto y componentes Dios"
        echo "  lint            : Verifica formato y análisis estático (requiere clang-format y clang-tidy)"
        echo "  format          : Formatea el código (requiere clang-format)"
        echo "  build           : Compila el firmware para la placa"
        echo ""
        echo "Con la placa conectada:"
        echo "  flash PUERTO    : Graba la placa y abre el monitor serie"
        echo "  monitor PUERTO  : Abre el monitor serie"
        echo ""
        echo "JOBS=1 ./run.sh build limita la compilación a un hilo en equipos con poca memoria."
        echo ""
        ;;
    *)
        echo "❌ Comando desconocido: $COMMAND"
        echo "Ejecute ./run.sh help para ver los comandos disponibles."
        exit 1
        ;;
esac
