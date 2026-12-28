# AGENTS.md

La fuente de verdad arquitectónica de este proyecto es `../srs-spec-backend-fastapi.md` (Clean Architecture en 4 círculos, Screaming DDD, SOLID y guantelete AST en `tests/test_architecture.py`).

## Reglas clave
- Imports absolutos `from src...` únicamente; `__init__.py` siempre de 0 bytes.
- `src/domain/` solo puede importar stdlib y `src.domain`.
- `src/application/` solo puede importar stdlib, `pydantic`, `src.domain` y `src.application`.
- `domain` y `application` no leen ni escriben archivos: lo hace un gateway de `src/adapters/`.
- Puertos en `domain/{ctx}/ports.py` con sufijo `*Port` (`ABC`/`Protocol`).
- Ejecutar `ruff check . && ruff format --check . && pyright && pytest -q` antes de commitear.
