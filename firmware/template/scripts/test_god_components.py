"""scripts/test_god_components.py — Detector Determinístico de Componentes Dios (C++).

Uso:
  - Con Pytest:  pytest scripts/test_god_components.py -v
  - Como Script: python3 scripts/test_god_components.py [--json] [--strict] [--top 5]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from cpp_lexico import analizar, archivos_cpp, find_project_root, limpiar

MAX_FILE_LINES = 400
MAX_CLASS_METHODS = 15
MAX_CLASS_LINES = 250
MAX_FUNC_LINES = 60
MAX_CYCLOMATIC = 10

_RAMAS = re.compile(r"\b(?:if|for|while|case|catch)\b|&&|\|\||\?")


def _motivos(*limites: tuple[int, int, str]) -> list[str]:
    return [f"{valor} {unidad} (> {maximo})" for valor, maximo, unidad in limites if valor > maximo]


def scan_directory(raiz: Path | None = None) -> dict[str, list[dict[str, Any]]]:
    """Métricas de archivos, clases y funciones de lib/ y src/, de mayor a menor."""
    raiz = raiz or find_project_root()
    archivos: list[dict[str, Any]] = []
    clases: list[dict[str, Any]] = []
    funciones: list[dict[str, Any]] = []
    for archivo in archivos_cpp(raiz, "lib", "src"):
        rel = archivo.relative_to(raiz).as_posix()
        codigo = archivo.read_text(encoding="utf-8")
        loc = sum(1 for linea in limpiar(codigo).splitlines() if linea.strip())
        archivos.append(
            {"donde": rel, "lineas": loc, "motivos": _motivos((loc, MAX_FILE_LINES, "líneas"))}
        )
        encontradas, metodos = analizar(codigo)
        for c in encontradas:
            motivos = _motivos(
                (c.metodos, MAX_CLASS_METHODS, "métodos"), (c.lineas, MAX_CLASS_LINES, "líneas")
            )
            clases.append(
                {
                    "donde": f"{rel}:{c.linea}",
                    "nombre": c.nombre,
                    "lineas": c.lineas,
                    "metodos": c.metodos,
                    "motivos": motivos,
                }
            )
        for f in metodos:
            complejidad = 1 + len(_RAMAS.findall(f.cuerpo))
            motivos = _motivos(
                (f.lineas, MAX_FUNC_LINES, "líneas"),
                (complejidad, MAX_CYCLOMATIC, "de complejidad"),
            )
            funciones.append(
                {
                    "donde": f"{rel}:{f.linea}",
                    "nombre": f.nombre,
                    "lineas": f.lineas,
                    "complejidad": complejidad,
                    "motivos": motivos,
                }
            )
    for grupo in (archivos, clases, funciones):
        grupo.sort(key=lambda x: x["lineas"], reverse=True)
    return {"files": archivos, "classes": clases, "functions": funciones}


def componentes_dios(datos: dict[str, list[dict[str, Any]]]) -> dict[str, list[dict[str, Any]]]:
    return {grupo: [x for x in items if x["motivos"]] for grupo, items in datos.items()}


def test_sin_componentes_dios() -> None:
    dios = componentes_dios(scan_directory())
    assert not any(dios.values()), json.dumps(dios, indent=2, ensure_ascii=False)


def main() -> int:
    parser = argparse.ArgumentParser(description="Detector Determinístico de God Components (C++)")
    parser.add_argument("--json", action="store_true", help="Salida JSON para LLMs")
    parser.add_argument("--strict", action="store_true", help="Sale con 1 si hay God Components")
    parser.add_argument("--top", type=int, default=5, help="Elementos por ranking")
    args = parser.parse_args()

    datos = scan_directory()
    dios = componentes_dios(datos)
    hay = any(dios.values())
    if args.json:
        ranking = {grupo: items[: args.top] for grupo, items in datos.items()}
        print(json.dumps({"god_components": dios, "top": ranking}, indent=2, ensure_ascii=False))
    else:
        print("🔍 REPORTE DE COMPONENTES DIOS (God Objects)")
        for grupo, items in datos.items():
            print(f"\n📊 {grupo}: {len(items)} analizados, {len(dios[grupo])} en alerta")
            for x in dios[grupo]:
                print(f"   ❌ {x['donde']} {x.get('nombre', '')} -> {', '.join(x['motivos'])}")
            for x in items[: args.top]:
                print(f"   • {x['lineas']:>4} líneas  {x['donde']} {x.get('nombre', '')}")
        print(
            "\n💡 Evalúe dividir los componentes en alerta."
            if hay
            else "\n🎉 Sin componentes Dios."
        )
    return 1 if hay and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
