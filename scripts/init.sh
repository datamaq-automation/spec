#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# init.sh — Scaffolding y Setup Canónico (Uncle Bob & Clean/FSD Spec)
# Repositorio: datamaq-automation/spec
#
# Uso:
#   curl -fsSL https://raw.githubusercontent.com/datamaq-automation/spec/main/scripts/init.sh | bash -s -- [backend|frontend|firmware|fullstack] [DIRECTORIO_DESTINO] [--upgrade|--force]
#   O localmente:
#   ./scripts/init.sh [backend|frontend|firmware|fullstack] [DIRECTORIO_DESTINO] [--upgrade|--force]
# ==============================================================================

REPO="datamaq-automation/spec"
REF="${SPEC_REF:-main}"  # Rama o commit de donde se descarga; el CI usa el commit que prueba
TARBALL_URL="https://codeload.github.com/${REPO}/tar.gz/${REF}"
RAW_BASE_URL="https://raw.githubusercontent.com/${REPO}/${REF}"
LOCAL_DIR="${SPEC_LOCAL_DIR:-}"

TYPE=""
TARGET_DIR=""
MODE="init"

print_usage() {
    echo ""
    echo "Uso: $0 [backend|frontend|firmware|fullstack] [DIRECTORIO_DESTINO] [--upgrade|--force]"
    echo ""
    echo "Modos:"
    echo "  (por defecto) : Inicialización segura. Se detiene si detecta un proyecto existente."
    echo "  --upgrade     : Actualiza únicamente validadores (tests/scripts) y .pre-commit-config.yaml."
    echo "                  No toca src/, docs/ ni configuraciones personalizadas."
    echo "  --force       : Sobreescribe el template completo realizando backup preventivo de docs/."
    echo ""
    echo "Ejemplos:"
    echo "  $0 backend mi-backend-app"
    echo "  $0 frontend . --upgrade"
    echo "  $0 backend . --force"
    echo "  $0 firmware mi-firmware"
    echo "  $0 fullstack mi-monorepo"
    echo ""
}

fetch_file() {
    local rel_path="$1"
    local dest_path="$2"
    mkdir -p "$(dirname "$dest_path")"
    if [[ -n "$LOCAL_DIR" ]]; then
        cp -a "${LOCAL_DIR}/${rel_path}" "$dest_path"
    else
        curl -fsSL "${RAW_BASE_URL}/${rel_path}" -o "$dest_path"
    fi
}

copy_template() {
    local tmpl_type="$1"
    local dest_dir="$2"
    mkdir -p "$dest_dir"
    if [[ -n "$LOCAL_DIR" ]]; then
        cp -a "${LOCAL_DIR}/${tmpl_type}/template/." "${dest_dir}/"
    else
        curl -sL "$TARBALL_URL" | tar -xzf - --strip-components=3 -C "$dest_dir" "spec-${REF}/${tmpl_type}/template"
    fi
}

upgrade_backend() {
    local dest_dir="$1"
    mkdir -p "${dest_dir}/tests"
    fetch_file "backend/template/tests/test_architecture.py" "${dest_dir}/tests/test_architecture.py"
    fetch_file "backend/template/tests/test_god_components.py" "${dest_dir}/tests/test_god_components.py"
    fetch_file "backend/template/tests/test_clean_design.py" "${dest_dir}/tests/test_clean_design.py"
    fetch_file "backend/template/.pre-commit-config.yaml" "${dest_dir}/.pre-commit-config.yaml"
}

upgrade_frontend() {
    local dest_dir="$1"
    mkdir -p "${dest_dir}/scripts"
    fetch_file "frontend/template/scripts/test_architecture.mjs" "${dest_dir}/scripts/test_architecture.mjs"
    fetch_file "frontend/template/scripts/test_god_components.mjs" "${dest_dir}/scripts/test_god_components.mjs"
    fetch_file "frontend/template/scripts/test_clean_design.mjs" "${dest_dir}/scripts/test_clean_design.mjs"
    fetch_file "frontend/template/.pre-commit-config.yaml" "${dest_dir}/.pre-commit-config.yaml"
}

write_fullstack_root_files() {
    local root_dir="$1"

    cat <<'EOF' > "${root_dir}/.gitignore"
# Python / Backend
.venv/
venv/
env/
ENV/
__pycache__/
*.py[cod]
*.class
.pytest_cache/
.coverage
htmlcov/
*.db
*.sqlite3

# Node / Frontend
node_modules/
.pnp
.pnp.js
dist/
dist-ssr/
*.local
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
.eslintcache
.stylelintcache
coverage/
playwright-report/
test-results/

# Variables de entorno y secretos
.env
.env.*
!.env.example
.env.local
.env.*.local

# Editores e IDEs
.vscode/*
!.vscode/settings.json
.idea/
*.swp
*.swo
EOF

    cat <<'EOF' > "${root_dir}/AGENTS.md"
# AGENTS.md

Monorepo Fullstack bajo especificación Clean Architecture + FSD.

## Fuentes de verdad arquitectónica
- Backend: `backend/docs/srs-spec-backend-fastapi.md` (guantelete AST en `backend/tests/test_*.py`).
- Frontend: `frontend/docs/srs-spec-frontend-vue-vite.md` (guantelete AST en `frontend/scripts/test_*.mjs`).
- Guía general: `docs/guia-andamiaje-proyectos.md`.

## Validación CI
- Ejecutar `./scripts/ci.sh` antes de commitear.
EOF

    cat <<'EOF' > "${root_dir}/README.md"
# Proyecto Fullstack

Monorepo generado con la especificación canónica `datamaq-automation/spec`.

## Estructura
- `backend/`: API FastAPI (Clean Architecture + Screaming DDD).
- `frontend/`: Aplicación Vue + Vite (Feature-Sliced Design).
- `docs/`: Guía de andamiaje y especificaciones técnicas.
- `scripts/ci.sh`: Orquestador de CI para backend y frontend.
EOF

    mkdir -p "${root_dir}/scripts"
    cat <<'EOF' > "${root_dir}/scripts/ci.sh"
#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ -f "${ROOT_DIR}/backend/scripts/ci.sh" ]]; then
    (cd "${ROOT_DIR}/backend" && bash scripts/ci.sh)
fi

if [[ -f "${ROOT_DIR}/frontend/scripts/ci.sh" ]]; then
    (cd "${ROOT_DIR}/frontend" && bash scripts/ci.sh)
fi
EOF
    chmod +x "${root_dir}/scripts/ci.sh"
}

run_gauntlet_python() {
    local work_dir="$1"
    local validators_dir="$2"
    (
        cd "$work_dir"
        if command -v python3 >/dev/null 2>&1; then
            python3 "${validators_dir}/test_architecture.py"
            python3 "${validators_dir}/test_god_components.py"
            python3 "${validators_dir}/test_clean_design.py"
        else
            echo "⚠️  [AVISO] python3 no disponible para validar localmente en este momento."
        fi
    )
}

run_gauntlet_node() {
    local work_dir="$1"
    (
        cd "$work_dir"
        if command -v node >/dev/null 2>&1; then
            node scripts/test_architecture.mjs
            node scripts/test_god_components.mjs
            node scripts/test_clean_design.mjs
        else
            echo "⚠️  [AVISO] node no disponible para validar localmente en este momento."
        fi
    )
}

# Parseo de argumentos
for arg in "$@"; do
    case "$arg" in
        backend|frontend|firmware|fullstack)
            TYPE="$arg"
            ;;
        --upgrade)
            MODE="upgrade"
            ;;
        --force)
            MODE="force"
            ;;
        --help|-h)
            print_usage
            exit 0
            ;;
        *)
            if [[ -z "$TARGET_DIR" ]]; then
                TARGET_DIR="$arg"
            fi
            ;;
    esac
done

if [[ -z "$TYPE" ]]; then
    echo "❌ [ERROR] Debe especificar el tipo de proyecto: 'backend', 'frontend', 'firmware' o 'fullstack'."
    print_usage
    exit 1
fi

if [[ -z "$TARGET_DIR" ]]; then
    TARGET_DIR="."
fi

SPEC_FILE_NAME="srs-spec-${TYPE}-fastapi.md"
if [[ "$TYPE" == "frontend" ]]; then
    SPEC_FILE_NAME="srs-spec-frontend-vue-vite.md"
elif [[ "$TYPE" == "firmware" ]]; then
    SPEC_FILE_NAME="srs-spec-firmware-arduino.md"
fi
SPEC_PATH="${TARGET_DIR}/docs/${SPEC_FILE_NAME}"

echo "======================================================================"
echo "🚀 Operación: $TYPE (Modo: $MODE)"
echo "📂 Destino: $(mkdir -p "$TARGET_DIR" && cd "$TARGET_DIR" && pwd)"
echo "======================================================================"

mkdir -p "$TARGET_DIR"

# Detección de proyecto preexistente
PROJECT_EXISTS=false
if [[ "$TYPE" == "fullstack" ]]; then
    if [[ -d "${TARGET_DIR}/backend/src" || -f "${TARGET_DIR}/backend/requirements.txt" || -f "${TARGET_DIR}/backend/docs/srs-spec-backend-fastapi.md" || \
          -d "${TARGET_DIR}/frontend/src" || -f "${TARGET_DIR}/frontend/package.json" || -f "${TARGET_DIR}/frontend/docs/srs-spec-frontend-vue-vite.md" ]]; then
        PROJECT_EXISTS=true
    fi
else
    if [[ -f "$SPEC_PATH" || -d "${TARGET_DIR}/src" || -f "${TARGET_DIR}/package.json" || -f "${TARGET_DIR}/requirements.txt" || -f "${TARGET_DIR}/platformio.ini" ]]; then
        PROJECT_EXISTS=true
    fi
fi

if [[ "$PROJECT_EXISTS" == "true" && "$MODE" == "init" ]]; then
    echo "⚠️  [ADVERTENCIA] Se detectó un proyecto preexistente en '$TARGET_DIR'."
    echo "Para evitar la sobreescritura accidental de tu especificación personalizada y código fuente:"
    echo "  --upgrade : Actualiza únicamente validadores (tests/scripts) y .pre-commit-config.yaml"
    echo "  --force   : Sobreescribe el template completo (realiza backup preventivo de docs/)"
    echo ""
    echo "Ejemplo:"
    echo "  $0 $TYPE $TARGET_DIR --upgrade"
    echo "  $0 $TYPE $TARGET_DIR --force"
    exit 1
fi

if [[ "$MODE" == "upgrade" ]]; then
    echo "🔄 Actualizando validadores arquitectónicos, tooling y guía pedagógica..."
    mkdir -p "${TARGET_DIR}/docs"
    fetch_file "docs/guia-andamiaje-proyectos.md" "${TARGET_DIR}/docs/guia-andamiaje-proyectos.md"
    if [[ "$TYPE" == "backend" ]]; then
        upgrade_backend "$TARGET_DIR"
    elif [[ "$TYPE" == "firmware" ]]; then
        mkdir -p "${TARGET_DIR}/scripts/tests"
        for validador in cpp_lexico test_architecture test_god_components test_clean_design tests/test_reglas; do
            fetch_file "firmware/template/scripts/${validador}.py" "${TARGET_DIR}/scripts/${validador}.py"
        done
        fetch_file "firmware/template/.pre-commit-config.yaml" "${TARGET_DIR}/.pre-commit-config.yaml"
    elif [[ "$TYPE" == "fullstack" ]]; then
        upgrade_backend "${TARGET_DIR}/backend"
        upgrade_frontend "${TARGET_DIR}/frontend"
    else
        upgrade_frontend "$TARGET_DIR"
    fi
else
    # Modo init o force
    if [[ "$MODE" == "force" ]]; then
        if [[ "$TYPE" == "fullstack" ]]; then
            for sub_spec in "${TARGET_DIR}/backend/docs/srs-spec-backend-fastapi.md" "${TARGET_DIR}/frontend/docs/srs-spec-frontend-vue-vite.md"; do
                if [[ -f "$sub_spec" ]]; then
                    BACKUP_SPEC="${sub_spec}.backup.$(date +%Y%m%d%H%M%S)"
                    echo "🛡️  Realizando backup preventivo de la especificación en: $BACKUP_SPEC"
                    cp "$sub_spec" "$BACKUP_SPEC"
                fi
            done
        elif [[ -f "$SPEC_PATH" ]]; then
            BACKUP_SPEC="${SPEC_PATH}.backup.$(date +%Y%m%d%H%M%S)"
            echo "🛡️  Realizando backup preventivo de la especificación en: $BACKUP_SPEC"
            cp "$SPEC_PATH" "$BACKUP_SPEC"
        fi
    fi

    if [[ "$TYPE" == "fullstack" ]]; then
        echo "📦 1/3 Descargando scaffolding de templates (backend + frontend)..."
        copy_template "backend" "${TARGET_DIR}/backend"
        copy_template "frontend" "${TARGET_DIR}/frontend"

        echo "📄 2/3 Descargando especificaciones SRS, guía pedagógica y archivos raíz..."
        mkdir -p "${TARGET_DIR}/backend/docs" "${TARGET_DIR}/frontend/docs" "${TARGET_DIR}/docs"
        fetch_file "backend/srs-spec-backend-fastapi.md" "${TARGET_DIR}/backend/docs/srs-spec-backend-fastapi.md"
        fetch_file "frontend/srs-spec-frontend-vue-vite.md" "${TARGET_DIR}/frontend/docs/srs-spec-frontend-vue-vite.md"
        fetch_file "docs/guia-andamiaje-proyectos.md" "${TARGET_DIR}/docs/guia-andamiaje-proyectos.md"
        write_fullstack_root_files "$TARGET_DIR"
    else
        # 1. Descargar y extraer el template correspondiente
        echo "📦 1/3 Descargando scaffolding del template ($TYPE)..."
        copy_template "$TYPE" "$TARGET_DIR"

        # 2. Descargar la especificación técnica SRS y guía pedagógica a docs/
        echo "📄 2/3 Descargando especificación SRS y guía pedagógica a docs/..."
        mkdir -p "${TARGET_DIR}/docs"
        if [[ "$TYPE" == "backend" ]]; then
            fetch_file "backend/srs-spec-backend-fastapi.md" "$SPEC_PATH"
        elif [[ "$TYPE" == "firmware" ]]; then
            fetch_file "firmware/srs-spec-firmware-arduino.md" "$SPEC_PATH"
        else
            fetch_file "frontend/srs-spec-frontend-vue-vite.md" "$SPEC_PATH"
        fi
        fetch_file "docs/guia-andamiaje-proyectos.md" "${TARGET_DIR}/docs/guia-andamiaje-proyectos.md"
    fi
fi

# Validar de inmediato el Guantelete de Restricciones
echo "🛡️  Ejecutando Guantelete de Restricciones sobre el proyecto..."
if [[ "$TYPE" == "backend" ]]; then
    run_gauntlet_python "$TARGET_DIR" "tests"
elif [[ "$TYPE" == "firmware" ]]; then
    run_gauntlet_python "$TARGET_DIR" "scripts"
elif [[ "$TYPE" == "fullstack" ]]; then
    run_gauntlet_python "${TARGET_DIR}/backend" "tests"
    run_gauntlet_node "${TARGET_DIR}/frontend"
else
    run_gauntlet_node "$TARGET_DIR"
fi

echo ""
echo "======================================================================"
if [[ "$MODE" == "upgrade" ]]; then
    echo "🎉 ¡Validadores y tooling de $TYPE actualizados con éxito en $TARGET_DIR!"
else
    echo "🎉 ¡Proyecto $TYPE inicializado con éxito en $TARGET_DIR!"
fi
echo "======================================================================"
if [[ "$TYPE" == "backend" ]]; then
    echo "Próximos pasos:"
    echo "  1. cd $TARGET_DIR"
    echo "  2. cp .env.example .env (si es un proyecto nuevo)"
    echo "  3. ./run.sh dev        # Levanta el servidor FastAPI en http://localhost:8000"
    echo "  4. ./run.sh test       # Ejecuta pytest y el Guantelete de Restricciones"
elif [[ "$TYPE" == "firmware" ]]; then
    echo "Próximos pasos:"
    echo "  1. cd $TARGET_DIR"
    echo "  2. ./run.sh test       # Pruebas en la PC, sin placa"
    echo "  3. ./run.sh build      # Compila para la placa (ambos requieren PlatformIO)"
elif [[ "$TYPE" == "fullstack" ]]; then
    echo "Próximos pasos:"
    echo "  1. cd $TARGET_DIR"
    echo "  2. cp backend/.env.example backend/.env && cp frontend/.env.example frontend/.env.local"
    echo "  3. ./scripts/ci.sh     # Ejecuta CI de backend y frontend"
else
    echo "Próximos pasos:"
    echo "  1. cd $TARGET_DIR"
    echo "  2. cp .env.example .env.local (si es un proyecto nuevo)"
    echo "  3. npm install"
    echo "  4. npm run test:all"
fi
echo "======================================================================"
