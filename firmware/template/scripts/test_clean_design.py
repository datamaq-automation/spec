"""scripts/test_clean_design.py — Detector Determinístico de Código Muerto y Sobreingeniería (C++).

Antipatrones:
  - GHOST_INTERFACE: clase abstracta con menos de 2 implementaciones, contando los dobles de test/.
  - DEEP_INHERITANCE: más de 2 niveles de herencia.
  - MIDDLE_MAN_METHOD: método que solo reenvía los mismos argumentos a otro del mismo nombre.
  - UNREACHABLE_HEADER: .hpp de producción que ningún archivo de producción incluye.
  - UNUSED_FUNCTION: función que producción no usa, aunque tenga pruebas. Compara nombres:
    si otra función usada se llama igual, no avisa.

Uso:
  - Con Pytest:  pytest scripts/test_clean_design.py -v
  - Como Script: python3 scripts/test_clean_design.py [--json] [--strict]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from cpp_lexico import analizar, archivos_cpp, capa_de, find_project_root, includes, limpiar

MAX_HERENCIA = 2
_REENVIO = re.compile(r"^\s*(?:return\s+)?\w+(?:\.|->)(\w+)\(([^()]*)\)\s*;\s*$")
_DIRECTIVA = re.compile(r"^[ \t]*#(?:\\\n|[^\n])*", re.MULTILINE)
# Fuera de un cuerpo, un nombre es un uso (y no una declaración) si sigue a uno de estos signos
_USO_EXTERNO = re.compile(r"[=(,{<]\s*&?\s*(?:\w*\s*::\s*)*(\w+)")
_VIRTUAL = re.compile(r"\bvirtual\b[^;{}()]*?(\w+)\s*\(")
_OVERRIDE = re.compile(r"(\w+)\s*\([^;{}]*\)[^;{}()]*\boverride\b")
_IMPLICITAS = {"begin", "end"}  # Las llama el for por rango


def _nombres_parametros(parametros: str) -> list[str]:
    nombres = []
    for p in parametros.split(","):
        palabras = re.findall(r"\w+", p.split("=")[0])
        if palabras:
            nombres.append(palabras[-1])
    return nombres


def _profundidad(
    clase: str, bases: dict[str, list[str]], vistas: frozenset[str] = frozenset()
) -> int:
    if clase in vistas:
        return 0
    propias = [b for b in bases.get(clase, []) if b in bases]
    return max((1 + _profundidad(b, bases, vistas | {clase}) for b in propias), default=0)


def _clases_y_metodos(raiz: Path) -> list[str]:
    errores: list[str] = []
    bases: dict[str, list[str]] = {}
    abstractas: dict[str, str] = {}
    lugares: dict[str, str] = {}
    for archivo in archivos_cpp(raiz, "src", "test"):
        rel = archivo.relative_to(raiz).as_posix()
        clases, funciones = analizar(archivo.read_text(encoding="utf-8"))
        for c in clases:
            bases.setdefault(c.nombre, []).extend(c.bases)
            lugares.setdefault(c.nombre, f"{rel}:{c.linea}")
            if c.abstracta and not rel.startswith("test/"):
                abstractas[c.nombre] = f"{rel}:{c.linea}"
        for f in funciones:
            m = _REENVIO.match(f.cuerpo)
            if not m or rel.startswith("test/"):
                continue
            argumentos = [a.strip() for a in m.group(2).split(",") if a.strip()]
            if m.group(1) == f.nombre.split("::")[-1] and argumentos == _nombres_parametros(
                f.parametros
            ):
                errores.append(
                    f"[MIDDLE_MAN_METHOD] {rel}:{f.linea} '{f.nombre}' solo reenvía la llamada"
                )
    for nombre, lugar in abstractas.items():
        cantidad = sum(nombre in b for b in bases.values())
        if cantidad < 2:
            errores.append(
                f"[GHOST_INTERFACE] {lugar} '{nombre}' tiene {cantidad} implementaciones, contando test/"
            )
    for nombre in bases:
        nivel = _profundidad(nombre, bases)
        if nivel > MAX_HERENCIA:
            errores.append(f"[DEEP_INHERITANCE] {lugares[nombre]} '{nombre}' tiene {nivel} niveles")
    return errores


def _cabeceras_sin_uso(raiz: Path) -> list[str]:
    errores: list[str] = []
    produccion = archivos_cpp(raiz, "src")
    incluidas = {
        cabecera for a in produccion for cabecera, _, _ in includes(a.read_text(encoding="utf-8"))
    }
    for archivo in produccion:
        rel = archivo.relative_to(raiz).as_posix()
        if rel == "src/secretos.example.hpp":  # Se copia como secretos.hpp, no se incluye
            continue
        if archivo.suffix in (".hpp", ".h") and not any(
            rel.endswith("/" + inc) for inc in incluidas
        ):
            errores.append(f"[UNREACHABLE_HEADER] {rel} no lo incluye nadie en producción")
    return errores


def _funciones_sin_uso(raiz: Path) -> list[str]:
    usos: Counter[str] = Counter()
    clases_propias: set[str] = set()
    virtuales: set[str] = set()
    redefinidas: set[str] = set()
    definidas: list[tuple[str, str, Counter[str]]] = []
    for archivo in archivos_cpp(raiz, "src"):
        rel = archivo.relative_to(raiz).as_posix()
        codigo = archivo.read_text(encoding="utf-8")
        clases, funciones = analizar(codigo)
        clases_propias |= {c.nombre for c in clases}
        externo = limpiar(codigo)
        virtuales |= set(_VIRTUAL.findall(externo))
        redefinidas |= set(_OVERRIDE.findall(externo))
        for f in funciones:
            en_cuerpo = Counter(re.findall(r"\w+", f.cuerpo))
            usos += en_cuerpo
            fin = f.inicio_cuerpo + len(f.cuerpo)
            externo = externo[: f.inicio_cuerpo] + " " * len(f.cuerpo) + externo[fin:]
            if capa_de(rel) != "raiz":  # setup() y loop() los llama Arduino
                definidas.append((f.nombre.split("::")[-1], f"{rel}:{f.linea}", en_cuerpo))
        for directiva in _DIRECTIVA.findall(externo):
            usos.update(re.findall(r"\w+", directiva))
        # Con los espacios sin juntar, los cuerpos borrados vuelven lentísima la búsqueda
        compacto = re.sub(r"\s+", " ", _DIRECTIVA.sub("", externo))
        usos.update(_USO_EXTERNO.findall(compacto))

    # Un override de una clase ajena al proyecto lo llama su librería
    omitidas = clases_propias | _IMPLICITAS | (redefinidas - virtuales)
    en_pruebas = {
        palabra
        for a in archivos_cpp(raiz, "test")
        for palabra in re.findall(r"\w+", limpiar(a.read_text(encoding="utf-8")))
    }
    return [
        f"[UNUSED_FUNCTION] {lugar} '{nombre}' "
        + ("solo la usan las pruebas" if nombre in en_pruebas else "no la usa nadie")
        for nombre, lugar, en_cuerpo in definidas
        if nombre not in omitidas
        and not nombre.startswith(("~", "operator"))
        and usos[nombre] <= en_cuerpo[nombre]  # Llamarse a sí misma no cuenta
    ]


def analizar_proyecto(raiz: Path | None = None) -> list[str]:
    raiz = raiz or find_project_root()
    return _clases_y_metodos(raiz) + _cabeceras_sin_uso(raiz) + _funciones_sin_uso(raiz)


def test_diseno_limpio() -> None:
    errores = analizar_proyecto()
    assert not errores, "\n" + "\n".join(errores)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Detector de código muerto y sobreingeniería (C++)"
    )
    parser.add_argument("--json", action="store_true", help="Salida JSON para LLMs")
    parser.add_argument("--strict", action="store_true", help="Sale con 1 si hay violaciones")
    args = parser.parse_args()

    errores = analizar_proyecto()
    if args.json:
        print(json.dumps({"violations": errores}, indent=2, ensure_ascii=False))
    else:
        print("🧹 REPORTE DE DISEÑO LIMPIO")
        for error in errores:
            print(f"   ❌ {error}")
        if not errores:
            print("🎉 Sin código muerto ni sobreingeniería detectados.")
    return 1 if errores and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
