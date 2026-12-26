"""scripts/test_architecture.py — El Guantelete de Restricciones Extremas (Firmware ESP32 + Arduino).

Análisis estático determinista de lib/ y src/ con la librería estándar de Python.
Las reglas y su motivo están en docs/srs-spec-firmware-arduino.md, sección 4.4.

Uso:
  - Con Pytest:  pytest scripts/test_architecture.py -v
  - Como Script: python3 scripts/test_architecture.py
"""

from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from collections.abc import Callable, Iterator
from pathlib import Path

from cpp_lexico import (
    CAPAS,
    CAPAS_PURAS,
    archivos_cpp,
    capa_de,
    find_project_root,
    includes,
    limpiar,
)

# Capas que cada capa puede usar, además de sí misma
DEPENDENCIAS: dict[str, set[str]] = {
    "domain": set(),
    "application": {"domain"},
    "adapters": {"domain", "application"},
    "infrastructure": {"domain", "application", "adapters"},
    "src": set(CAPAS),
}

# Cabeceras estándar admitidas en las capas puras: no reservan heap, no bloquean, no hacen E/S.
_STD_PURAS = (
    "algorithm array atomic bitset cassert cctype cerrno cfloat charconv chrono cinttypes climits "
    "cmath cstddef cstdint cstdlib cstring ctime initializer_list iterator "
    "limits numeric optional ratio string_view tuple type_traits "
    "utility variant "
)
STD_PURAS = frozenset(_STD_PURAS.split())
# cstdio solo en adapters, para snprintf
STD_POR_CAPA = {"adapters": STD_PURAS | {"cstdio"}}

TODAS = (*CAPAS, "src")

Hallazgo = tuple[str, str]  # (ruta relativa, mensaje)


def _fuentes(raiz: Path, *carpetas: str) -> Iterator[tuple[str, str]]:
    for archivo in archivos_cpp(raiz, *(carpetas or ("lib", "src"))):
        yield archivo.relative_to(raiz).as_posix(), archivo.read_text(encoding="utf-8")


def _buscar(texto: str, patron: re.Pattern[str]) -> Iterator[tuple[int, str]]:
    for m in patron.finditer(texto):
        yield texto.count("\n", 0, m.start()) + 1, m.group().strip()


# ==============================================================================
# 1. Capas
# ==============================================================================


def verify_dependencias_de_capas(raiz: Path) -> list[Hallazgo]:
    """Cada capa incluye solo capas internas; las puras, además, solo cabeceras estándar admitidas."""
    errores: list[Hallazgo] = []
    for rel, codigo in _fuentes(raiz):
        capa = capa_de(rel)
        if not capa:
            continue
        for cabecera, _, linea in includes(codigo):
            destino = cabecera.split("/")[0]
            if "/" in cabecera and destino in CAPAS:
                if destino != capa and destino not in DEPENDENCIAS[capa]:
                    errores.append((rel, f"{linea}: '{capa}' no puede incluir '{cabecera}'"))
            elif capa in CAPAS_PURAS and cabecera not in STD_POR_CAPA.get(capa, STD_PURAS):
                errores.append(
                    (
                        rel,
                        f"{linea}: '{cabecera}' no está admitida en '{capa}' (va en infrastructure)",
                    )
                )
    return errores


def verify_includes_absolutos(raiz: Path) -> list[Hallazgo]:
    """Prohíbe rutas relativas: los includes parten de la capa ("domain/...")."""
    return [
        (rel, f"{linea}: include relativo '{cabecera}'; use la ruta desde la capa")
        for rel, codigo in _fuentes(raiz)
        for cabecera, _, linea in includes(codigo)
        if cabecera.startswith(".") or "/../" in cabecera
    ]


# ==============================================================================
# 2. Robustez en ejecución
# ==============================================================================

_HEAP = re.compile(r"\b(?:new\b|delete\b(?!\s*;)|(?:m|c|re)alloc\s*\(|free\s*\()")
_SALIDA = re.compile(
    r"(?<![.\w])(?:printf|puts|putchar|ets_printf)\s*\(|\bstd::(?:cout|cerr|clog)\b"
)
_ESPERA = re.compile(r"(?<![.\w])delay\s*\(")
_REINICIA = re.compile(r"\b(?:ESP\s*\.\s*restart|esp_restart|abort|ESP_ERROR_CHECK)\s*\(")
_PIN = re.compile(
    r"\bGPIO_NUM_\d+"
    r"|\b(?:pinMode|digital(?:Read|Write)|analog(?:Read|Write)|attachInterrupt|ledcAttachPin)\s*\(\s*\d+"
)


def _verificar_patron(
    raiz: Path, patron: re.Pattern[str], mensaje: str, capas: tuple[str, ...]
) -> list[Hallazgo]:
    return [
        (rel, f"{linea}: '{texto}' {mensaje}")
        for rel, codigo in _fuentes(raiz)
        if capa_de(rel) in capas
        for linea, texto in _buscar(limpiar(codigo), patron)
    ]


def verify_sin_memoria_dinamica(raiz: Path) -> list[Hallazgo]:
    """Sin heap explícito en las capas puras (los contenedores dinámicos ya los bloquea la regla 1)."""
    return _verificar_patron(
        raiz, _HEAP, "usa heap; use almacenamiento estático, std::array", CAPAS_PURAS
    )


def verify_sin_salida_directa(raiz: Path) -> list[Hallazgo]:
    """Los mensajes salen por Serial o log_x, en infrastructure o src/."""
    return _verificar_patron(raiz, _SALIDA, "escribe directo a consola; use Serial o log_x", TODAS)


def verify_sin_esperas_bloqueantes(raiz: Path) -> list[Hallazgo]:
    """delay() detiene todas las actividades: se compara millis() con la última ejecución."""
    return _verificar_patron(raiz, _ESPERA, "bloquea el equipo; compare millis()", TODAS)


def verify_sin_reinicio_fuera_de_src(raiz: Path) -> list[Hallazgo]:
    """Solo src/ puede decidir un reinicio; el resto informa el error a quien llama."""
    return _verificar_patron(raiz, _REINICIA, "reinicia el equipo; solo se admite en src/", CAPAS)


def verify_configuracion_centralizada(raiz: Path) -> list[Hallazgo]:
    """config.hpp, secretos.hpp y los números de pin quedan en src/ y se pasan por constructor."""
    incluidos = [
        (rel, f"{linea}: '{cabecera}' se incluye solo en src/; inyecte el valor")
        for rel, codigo in _fuentes(raiz, "lib")
        for cabecera, _, linea in includes(codigo)
        if Path(cabecera).name in ("config.hpp", "secretos.hpp", "secretos.example.hpp")
        and capa_de(rel) == "infrastructure"
    ]
    return incluidos + _verificar_patron(
        raiz, _PIN, "es un pin fijo: se define en src/config.hpp y se inyecta", CAPAS
    )


# ==============================================================================
# 3. Secretos
# ==============================================================================

_SECRETOS = (
    re.compile(
        r"""\w*(?:password|passwd|contrasena|secret|api_?key|token|psk|wifi_pass)\w*(?:\[\])?"""
        r"""\s*(?:=\s*\{?|\{)\s*"[^"\s]{6,}\"""",
        re.IGNORECASE,
    ),
    re.compile(r"-----BEGIN (?:\w+ )*PRIVATE KEY-----"),
    re.compile(r"\"eyJ[\w-]{10,}\.[\w-]{10,}"),
    re.compile(r"\b\w+://[^:/\s\"]+:[^@/\s\"]+@"),
)


def verify_sin_secretos(raiz: Path) -> list[Hallazgo]:
    """Sin credenciales en el código; src/secretos.hpp existe solo en la máquina local.

    src/secretos.example.hpp sí se versiona, por eso también se revisa: sus valores van vacíos.
    """
    errores = [
        (rel, f"{linea}: posible credencial en el código; va en NVS o src/secretos.hpp")
        for rel, codigo in _fuentes(raiz)
        if rel != "src/secretos.hpp"
        for patron in _SECRETOS
        for linea, _ in _buscar(limpiar(codigo, conservar_cadenas=True), patron)
    ]
    gitignore = raiz / ".gitignore"
    lineas = gitignore.read_text(encoding="utf-8").split() if gitignore.exists() else []
    if "src/secretos.hpp" not in lineas:
        errores.append((".gitignore", "debe excluir 'src/secretos.hpp'"))
    errores += [
        (rel, "archivo sensible versionado en git")
        for rel in _archivos_git(raiz)
        if Path(rel).name in ("secretos.hpp", ".env") or rel.endswith((".pem", ".key"))
    ]
    return errores


def _archivos_git(raiz: Path) -> list[str]:
    try:
        res = subprocess.run(
            ["git", "-C", str(raiz), "ls-files"], capture_output=True, text=True, check=False
        )
    except FileNotFoundError:
        return []
    return res.stdout.splitlines() if res.returncode == 0 else []


# ==============================================================================
# 4. Trazabilidad y árbol
# ==============================================================================

_CTX = r"[a-z][a-z0-9_]*"
_RESTO = r"(?:[a-z0-9_]+/)*[a-z0-9_]+"
_ARBOL = tuple(
    re.compile(p)
    for p in (
        rf"^src/{_RESTO}\.(?:cpp|hpp)$",
        r"^src/secretos\.example\.hpp$",
        rf"^lib/(?:{'|'.join(CAPAS)})/library\.json$",
        rf"^lib/(?P<c>domain|infrastructure)/include/(?P=c)/{_CTX}/{_RESTO}\.hpp$",
        rf"^lib/application/include/application/{_CTX}/use_cases/{_RESTO}\.hpp$",
        rf"^lib/adapters/include/adapters/{_CTX}/(?:controllers|presenters|gateways)/{_RESTO}\.hpp$",
        rf"^lib/(?:domain|infrastructure)/src/{_CTX}/{_RESTO}\.(?:cpp|hpp)$",
        rf"^lib/application/src/{_CTX}/use_cases/{_RESTO}\.cpp$",
        rf"^lib/adapters/src/{_CTX}/(?:controllers|presenters|gateways)/{_RESTO}\.cpp$",
        rf"^test/test_{_CTX}/(?:main|{_RESTO}_test)\.cpp$",
        rf"^test/test_{_CTX}/{_RESTO}\.hpp$",
    )
)


def verify_cabecera_de_ruta(raiz: Path) -> list[Hallazgo]:
    """La primera línea es '// ruta/relativa' y cada .hpp declara #pragma once."""
    errores: list[Hallazgo] = []
    for rel, codigo in _fuentes(raiz, "lib", "src", "test"):
        if codigo.split("\n", 1)[0].strip() != f"// {rel}":
            errores.append((rel, f"la primera línea debe ser '// {rel}'"))
        if rel.endswith((".hpp", ".h")) and "#pragma once" not in limpiar(codigo):
            errores.append((rel, "falta '#pragma once'"))
    return errores


def verify_arbol_canonico(raiz: Path) -> list[Hallazgo]:
    """Todo archivo de src/, lib/ y test/ tiene su lugar en el árbol de 4.2."""
    return [
        (rel, "no coincide con el árbol canónico de 4.2")
        for carpeta in ("src", "lib", "test")
        for archivo in sorted((raiz / carpeta).rglob("*"))
        if archivo.is_file()
        for rel in [archivo.relative_to(raiz).as_posix()]
        if not any(p.match(rel) for p in _ARBOL)
    ]


# ==============================================================================
# Excepciones declaradas
# ==============================================================================

SUITES: dict[str, tuple[str, Callable[[Path], list[Hallazgo]]]] = {
    "test_dependencias_de_capas": ("Dependencias entre capas", verify_dependencias_de_capas),
    "test_includes_absolutos": ("Includes absolutos desde la capa", verify_includes_absolutos),
    "test_sin_memoria_dinamica": ("Sin heap en capas puras", verify_sin_memoria_dinamica),
    "test_sin_salida_directa": ("Mensajes solo por Serial o log_x", verify_sin_salida_directa),
    "test_sin_esperas_bloqueantes": ("Sin delay()", verify_sin_esperas_bloqueantes),
    "test_sin_reinicio_fuera_de_src": (
        "Sin reinicios fuera de src/",
        verify_sin_reinicio_fuera_de_src,
    ),
    "test_configuracion_centralizada": (
        "Configuración y pines solo en src/",
        verify_configuracion_centralizada,
    ),
    "test_sin_secretos": ("Sin secretos en código ni en git", verify_sin_secretos),
    "test_cabecera_de_ruta": ("Cabecera de ruta y #pragma once", verify_cabecera_de_ruta),
    "test_arbol_canonico": ("Árbol canónico", verify_arbol_canonico),
}


def _cargar_excepciones(raiz: Path) -> list[tuple[str, str, str]]:
    archivo = raiz / "scripts" / "excepciones.py"
    if not archivo.exists():
        return []
    spec = importlib.util.spec_from_file_location("_excepciones_proyecto", archivo)
    assert spec is not None and spec.loader is not None
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = modulo  # Lo necesita @dataclass
    spec.loader.exec_module(modulo)
    return [(e.regla, e.ruta, e.issue) for e in modulo.EXCEPCIONES]


def ejecutar(regla: str, raiz: Path | None = None) -> list[str]:
    """Corre una regla, descuenta sus excepciones y denuncia las que ya no hacen falta."""
    raiz = raiz or find_project_root()
    exceptuadas = {ruta for r, ruta, _ in _cargar_excepciones(raiz) if r == regla}
    hallazgos = SUITES[regla][1](raiz)
    errores = [f"{ruta}:{msj}" for ruta, msj in hallazgos if ruta not in exceptuadas]
    caducas = exceptuadas - {ruta for ruta, _ in hallazgos}
    return errores + [
        f"scripts/excepciones.py: '{r}' ya cumple '{regla}'; borrala" for r in sorted(caducas)
    ]


def verificar_excepciones(raiz: Path | None = None) -> list[str]:
    """Toda excepción apunta a una regla existente y a un issue."""
    errores: list[str] = []
    for regla, ruta, issue in _cargar_excepciones(raiz or find_project_root()):
        if regla not in SUITES:
            errores.append(f"scripts/excepciones.py: la regla '{regla}' no existe ('{ruta}')")
        if not re.match(r"^https?://\S+/issues/\d+/?$", issue):
            errores.append(
                f"scripts/excepciones.py: '{ruta}' necesita la URL de un issue, no '{issue}'"
            )
    return errores


# ==============================================================================
# Suite de Pytest y CLI
# ==============================================================================


def _afirmar(regla: str) -> None:
    errores = ejecutar(regla)
    assert not errores, f"\n❌ {len(errores)} violaciones:\n" + "\n".join(
        f"  • {e}" for e in errores
    )


def test_dependencias_de_capas() -> None:
    _afirmar("test_dependencias_de_capas")


def test_includes_absolutos() -> None:
    _afirmar("test_includes_absolutos")


def test_sin_memoria_dinamica() -> None:
    _afirmar("test_sin_memoria_dinamica")


def test_sin_salida_directa() -> None:
    _afirmar("test_sin_salida_directa")


def test_sin_esperas_bloqueantes() -> None:
    _afirmar("test_sin_esperas_bloqueantes")


def test_sin_reinicio_fuera_de_src() -> None:
    _afirmar("test_sin_reinicio_fuera_de_src")


def test_configuracion_centralizada() -> None:
    _afirmar("test_configuracion_centralizada")


def test_sin_secretos() -> None:
    _afirmar("test_sin_secretos")


def test_cabecera_de_ruta() -> None:
    _afirmar("test_cabecera_de_ruta")


def test_arbol_canonico() -> None:
    _afirmar("test_arbol_canonico")


def test_excepciones_validas() -> None:
    assert not verificar_excepciones()


def main() -> int:
    print("=" * 70)
    print("🛡️  EJECUTANDO EL GUANTELETE DE RESTRICCIONES (Firmware ESP32 + Arduino)")
    print("=" * 70)
    resultados = [(titulo, ejecutar(regla)) for regla, (titulo, _) in SUITES.items()]
    resultados.append(("Excepciones válidas", verificar_excepciones()))

    total = 0
    for i, (titulo, errores) in enumerate(resultados, start=1):
        total += len(errores)
        if errores:
            print(f"\n❌ [FALLÓ] {i}. {titulo}: {len(errores)} violaciones")
            for error in errores:
                print(f"   • {error}")
        else:
            print(f"✅ [APROBADO] {i}. {titulo}")

    print("=" * 70)
    print(
        f"💥 {total} violaciones detectadas."
        if total
        else "🎉 100% de las restricciones superadas."
    )
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
