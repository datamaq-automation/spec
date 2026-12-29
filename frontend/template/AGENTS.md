# AGENTS.md

Guía operativa para agentes IA sobre la plantilla frontend (**Vue 3 + Vite + TypeScript**) basada en **Feature-Sliced Design (FSD)** y el Guantelete de Restricciones en `scripts/test_architecture.mjs`.

## Arquitectura FSD en 4 Capas

Dirección estricta de dependencias (unidireccional):

`app` -> `features` -> `core` -> `shared`

- **`src/app/`**: Entrada de la SPA (`main.ts`, `App.vue`, router, plugins, estilos globales). Puede importar de `features`, `core` y `shared`.
- **`src/features/`**: Dominios funcionales aislados. Solo pueden importar de `core` y `shared` (prohibido importar entre features o desde `app`).
- **`src/core/`**: Lógica de negocio y contratos 100% TypeScript puro (prohibidos `.vue`). Solo puede importar de `shared`.
- **`src/shared/`**: Utilidades, UI base y clientes sin estado de negocio. No importa de `core`, `features` ni `app`.

## Las 14 Reglas del Guantelete (`scripts/test_architecture.mjs`)

1. Cero secretos o credenciales hardcodeadas.
2. Cero `v-html` no sanitizado (prevención XSS / OWASP).
3. Variables de entorno cliente con prefijo `VITE_`.
4. Jerarquía vertical estricta (`app -> features -> core -> shared`).
5. Aislamiento horizontal: cero imports cross-feature.
6. Capa `core/` 100% `.ts` (cero componentes `.vue`).
7. Tipado estricto: prohibido `any` explícito.
8. Integridad del compilador: cero `@ts-ignore`, `@ts-nocheck`, `@ts-expect-error`.
9. Imports absolutos mediante alias `@/` (prohibidos `../` entre capas).
10. Control de barriles: prohibido `export *` fuera de `features/`.
11. Observabilidad: cero `console.log` no estructurado.
12. Semántica UI/UX e interactividad (`role` y `tabindex` en elementos interactivos).
13. Accesibilidad A11y en medios e imágenes (`alt`).
14. Cabecera de path relativo en la primera línea de cada archivo fuente.

## Comandos

- Orquestador local: `./run.sh help` (`dev`, `build`, `test`, `gauntlet`, `audit`, `lint`, `format`, `install`).
- Pipeline CI completo: `./scripts/ci.sh` (ejecuta las 3 auditorías AST/FSD estrictas y, si existe `node_modules/`, corre `lint`, `type-check`, `format:check` y `test:unit`).
