"""scripts/cpp_lexico.py — Lectura léxica de C++ para los validadores (sin dependencias externas).

No es un compilador: borra comentarios y literales y ubica clases y funciones contando llaves.
No expande macros ni plantillas. Alcanza para el estilo de código que exige el spec.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

CAPAS_PURAS = ("domain", "application", "adapters")
CAPAS = (*CAPAS_PURAS, "placa")
EXTENSIONES = (".hpp", ".cpp", ".h", ".c", ".cc", ".hh")

_TOKEN = re.compile(
    r"""
    (?P<comentario>//(?:\\\n|[^\n])*|/\*.*?\*/)
  | (?P<cruda>\b(?:u8|[uUL])?R"(?P<delim>[^()\s\\]{0,16})\(.*?\)(?P=delim)")
  | (?P<cadena>"(?:\\.|[^"\\\n])*")
  | (?P<separador>(?<=[0-9a-fA-F])'(?=[0-9a-fA-F]))
  | (?P<caracter>'(?:\\.|[^'\\\n])+')
    """,
    re.DOTALL | re.VERBOSE,
)
_INCLUDE = re.compile(r'^[ \t]*#[ \t]*include[ \t]*([<"])([^>"\n]+)[>"]', re.MULTILINE)
_CONTROL = re.compile(r"^\s*(?:if|for|while|switch|do|else|try|catch|return)\b")
_CLASE = re.compile(
    r"(?<!enum )\b(?:class|struct|union)\s+(?:\[\[[^\]]*\]\]\s*)?(\w+)\s*(?:final\s*)?"
    r"(?::(?!:)\s*(?P<bases>.*))?$",
    re.DOTALL,
)
_NOMBRE_FUNCION = re.compile(
    r"((?:\w+\s*::\s*)*~?\w+|operator\s*[^\s\w(]+|operator\s*\(\s*\))\s*\("
)
_INICIALIZADORES = re.compile(r"\)\s*(?:noexcept\s*)?:(?!:)")


@dataclass
class Funcion:
    nombre: str
    linea: int
    lineas: int
    parametros: str
    cuerpo: str
    inicio_cuerpo: int  # Posición del cuerpo en el archivo


@dataclass
class Clase:
    nombre: str
    linea: int
    lineas: int = 0
    bases: list[str] = field(default_factory=list)
    metodos: int = 0
    abstracta: bool = False


def find_project_root() -> Path:
    """Raíz del proyecto: el directorio que contiene scripts/."""
    return Path(__file__).resolve().parent.parent


def archivos_cpp(raiz: Path, *carpetas: str) -> list[Path]:
    """Archivos C/C++ de las carpetas indicadas, en orden estable."""
    return sorted(
        p
        for carpeta in carpetas
        for p in (raiz / carpeta).rglob("*")
        if p.is_file() and p.suffix in EXTENSIONES
    )


def capa_de(rel: str) -> str:
    """Capa de una ruta relativa: una de CAPAS, 'raiz' (src/main.cpp) o '' si no tiene."""
    partes = rel.split("/")
    if partes[0] != "src":
        return ""
    if len(partes) == 2:
        return "raiz"
    if partes[1] == "placa":
        return "placa"
    if len(partes) > 3 and partes[2] in CAPAS_PURAS:
        return partes[2]
    return ""


def _blanquear(texto: str) -> str:
    return re.sub(r"[^\n]", " ", texto)


def limpiar(codigo: str, conservar_cadenas: bool = False) -> str:
    """Reemplaza comentarios (y literales) por espacios, sin mover líneas ni columnas."""

    def _reemplazo(m: re.Match[str]) -> str:
        if m.lastgroup == "comentario" or m.group("comentario"):
            return _blanquear(m.group())
        return m.group() if conservar_cadenas else _blanquear(m.group())

    return _TOKEN.sub(_reemplazo, codigo)


def includes(codigo: str) -> list[tuple[str, bool, int]]:
    """Lista de (cabecera, es_del_sistema, línea)."""
    texto = limpiar(codigo, conservar_cadenas=True)
    return [
        (m.group(2), m.group(1) == "<", linea_de(texto, m.start(1)))
        for m in _INCLUDE.finditer(texto)
    ]


def linea_de(texto: str, pos: int) -> int:
    return texto.count("\n", 0, pos) + 1


def _cierre(texto: str, apertura: int) -> int:
    """Posición de la llave que cierra a la de `apertura`."""
    nivel = 0
    for i in range(apertura, len(texto)):
        if texto[i] == "{":
            nivel += 1
        elif texto[i] == "}":
            nivel -= 1
            if nivel == 0:
                return i
    return len(texto) - 1


def _parametros(encabezado: str, desde: int) -> str:
    nivel = 0
    for i in range(desde, len(encabezado)):
        if encabezado[i] == "(":
            nivel += 1
        elif encabezado[i] == ")":
            nivel -= 1
            if nivel == 0:
                return encabezado[desde + 1 : i]
    return ""


def _bases(texto: str) -> list[str]:
    sin_plantillas = re.sub(r"<[^<>]*>", "", texto)
    nombres = []
    for base in sin_plantillas.split(","):
        palabras = re.findall(
            r"[\w:]+", re.sub(r"\b(?:public|protected|private|virtual)\b", "", base)
        )
        if palabras:
            nombres.append(palabras[-1].split("::")[-1])
    return nombres


def analizar(codigo: str) -> tuple[list[Clase], list[Funcion]]:
    """Extrae clases y funciones con cuerpo de un archivo C++."""
    texto = limpiar(codigo)
    texto = re.sub(
        r"^[ \t]*#(?:\\\n|[^\n])*", lambda m: _blanquear(m.group()), texto, flags=re.MULTILINE
    )
    clases: list[Clase] = []
    funciones: list[Funcion] = []
    pila: list[tuple[Clase | None, int]] = []
    inicio = i = parentesis = 0

    while i < len(texto):
        c = texto[i]
        if c in "([":
            parentesis += 1
        elif c in ")]":
            parentesis -= 1
        elif parentesis > 0:
            pass
        elif c == ";":
            _registrar_declaracion(texto[inicio:i], pila)
            inicio = i + 1
        elif c == "}":
            if pila:
                clase, apertura = pila.pop()
                if clase:
                    clase.lineas = linea_de(texto, i) - linea_de(texto, apertura) + 1
            inicio = i + 1
        elif c == "{":
            crudo = texto[inicio:i]
            encabezado = re.sub(r"\b(?:public|private|protected)\s*:(?!:)", _espacios, crudo)
            fin = _cierre(texto, i)
            sin_plantilla = re.sub(
                r"\btemplate\s*<[^{;]*?>\s*(?=class|struct)", _espacios, encabezado
            )
            clase_m = _CLASE.search(sin_plantilla)
            comienzo = inicio + len(encabezado) - len(encabezado.lstrip())
            if re.match(r"^\s*(?:inline\s+)?namespace\b|^\s*extern\s*$", encabezado) or re.match(
                r'^\s*extern\s+"C"\s*$', encabezado
            ):
                pila.append((None, i))
                inicio = i + 1
            elif clase_m and "(" not in sin_plantilla[: clase_m.start()]:
                clase = Clase(clase_m.group(1), linea_de(texto, comienzo))
                clase.bases = _bases(clase_m.group("bases") or "")
                clases.append(clase)
                pila.append((clase, comienzo))
                inicio = i + 1
            else:
                nombre_m = _NOMBRE_FUNCION.search(encabezado)
                es_funcion = (
                    nombre_m is not None
                    and not _CONTROL.match(encabezado)
                    and "=" not in encabezado[: nombre_m.start()]
                )
                if es_funcion and nombre_m:
                    if _INICIALIZADORES.search(encabezado) and re.search(r"[\w>]\s*$", encabezado):
                        i = fin + 1  # Inicializador de miembro con llaves: a_{x}
                        continue
                    funciones.append(
                        Funcion(
                            nombre=re.sub(r"\s+", "", nombre_m.group(1)),
                            linea=linea_de(texto, comienzo),
                            lineas=linea_de(texto, fin) - linea_de(texto, comienzo) + 1,
                            parametros=_parametros(encabezado, nombre_m.end() - 1),
                            cuerpo=texto[i + 1 : fin],
                            inicio_cuerpo=i + 1,
                        )
                    )
                    if pila and pila[-1][0]:
                        pila[-1][0].metodos += 1
                    inicio = fin + 1
                i = fin + 1  # Función completa, enum o inicializador
                continue
        i += 1
    return clases, funciones


def _espacios(m: re.Match[str]) -> str:
    return _blanquear(m.group())


def _registrar_declaracion(sentencia: str, pila: list[tuple[Clase | None, int]]) -> None:
    """Cuenta métodos declarados sin cuerpo y marca la clase si alguno es virtual puro."""
    clase = pila[-1][0] if pila else None
    m = _NOMBRE_FUNCION.search(sentencia)
    if clase is None or m is None or "=" in sentencia[: m.start()]:
        return
    clase.metodos += 1
    if re.search(r"\bvirtual\b", sentencia) and re.search(r"=\s*0\s*$", sentencia):
        clase.abstracta = True
