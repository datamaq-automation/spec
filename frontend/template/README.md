# Frontend Template (Vue 3 + Vite + TypeScript + FSD)

Plantilla canónica frontend basada en **Feature-Sliced Design (FSD)** en 4 capas, tipado estricto y validadores determinísticos sin dependencias externas.

## Estructura del Proyecto

```text
.
├── src/
│   ├── app/        # Bootstrap SPA, router, App.vue y configuración global
│   ├── features/   # Módulos de dominio aislados (composables, vistas, componentes)
│   ├── core/       # Reglas de negocio y tipos en TypeScript puro (sin .vue)
│   └── shared/     # Utilidades, componentes UI base y adaptadores compartidos
├── scripts/
│   ├── test_architecture.mjs    # Guantelete FSD de 14 reglas
│   ├── test_god_components.mjs  # Detector de God Files, God Classes y God Functions
│   ├── test_clean_design.mjs    # Detector de código muerto y sobreingeniería
│   └── ci.sh                    # Pipeline de verificación continua
├── tests/          # Pruebas unitarias, gobernanza y E2E (Playwright)
├── run.sh          # Orquestador de tareas de desarrollo y auditoría
└── AGENTS.md       # Guía concisa para agentes IA
```

## Comandos Principales

```bash
./run.sh install     # Instala dependencias npm
./run.sh dev         # Inicia servidor de desarrollo Vite
./run.sh build       # Compila tipos (vue-tsc) y bundle de producción
./run.sh test        # Ejecuta tests unitarios (Vitest)
./run.sh gauntlet    # Ejecuta el Guantelete de Arquitectura (14 reglas)
./run.sh audit       # Ejecuta test_god_components.mjs y test_clean_design.mjs (--strict)
./run.sh lint        # Verifica ESLint, vue-tsc y Prettier
./run.sh format      # Formatea código con Prettier
./scripts/ci.sh      # Ejecuta validadores estrictos + checks npm (si hay node_modules)
```
