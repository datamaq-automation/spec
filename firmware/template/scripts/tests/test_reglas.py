"""scripts/tests/test_reglas.py — Pruebas de los validadores: cada regla acepta y rechaza lo debido."""

from __future__ import annotations

import shutil
import time
from pathlib import Path

import pytest

from cpp_lexico import analizar, find_project_root, includes, limpiar
from test_architecture import SUITES, ejecutar, verificar_excepciones
from test_clean_design import analizar_proyecto
from test_god_components import componentes_dios, scan_directory

DOMINIO = "src/salud/domain/malo.cpp"
INFRA = "src/placa/sistema/malo.cpp"


@pytest.fixture
def proyecto(tmp_path: Path) -> Path:
    """Copia de la plantilla, que cumple todas las reglas."""
    raiz = find_project_root()
    for carpeta in ("src", "test", "scripts"):
        shutil.copytree(
            raiz / carpeta, tmp_path / carpeta, ignore=shutil.ignore_patterns("__pycache__")
        )
    shutil.copy(raiz / ".gitignore", tmp_path)
    (tmp_path / "scripts/excepciones.py").write_text("EXCEPCIONES = ()\n", encoding="utf-8")
    return tmp_path


def _escribir(raiz: Path, rel: str, codigo: str) -> None:
    destino = raiz / rel
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(f"// {rel}\n{codigo}\n", encoding="utf-8")


@pytest.mark.parametrize(
    ("regla", "rel", "codigo"),
    [
        ("test_dependencias_de_capas", DOMINIO, '#include "salud/application/x.hpp"'),
        ("test_dependencias_de_capas", DOMINIO, '#include "otro/adapters/x.hpp"'),
        ("test_dependencias_de_capas", DOMINIO, '#include "placa/x.hpp"'),
        ("test_dependencias_de_capas", "src/a/adapters/x.cpp", '#include "placa/x.hpp"'),
        ("test_dependencias_de_capas", DOMINIO, '#include "freertos/FreeRTOS.h"'),
        ("test_dependencias_de_capas", DOMINIO, "#include <Arduino.h>"),
        ("test_dependencias_de_capas", DOMINIO, "#include <vector>"),
        ("test_dependencias_de_capas", DOMINIO, "#include <cstdio>"),
        ("test_includes_absolutos", INFRA, '#include "../otro/x.hpp"'),
        ("test_sin_memoria_dinamica", DOMINIO, "int* p = new int[4];"),
        ("test_sin_memoria_dinamica", DOMINIO, "void f() { void* p = malloc(4); }"),
        ("test_sin_salida_directa", INFRA, 'void f() { printf("x"); }'),
        ("test_reinicio_solo_en_la_raiz", INFRA, "void f() { ESP.restart(); }"),
        ("test_sin_esperas_bloqueantes", INFRA, "void f() { delay(10); }"),
        ("test_sin_esperas_bloqueantes", "src/red.cpp", "void f() { delay(10); }"),
        ("test_configuracion_centralizada", INFRA, '#include "config.hpp"'),
        ("test_configuracion_centralizada", INFRA, "void f() { pinMode(18, OUTPUT); }"),
        ("test_configuracion_centralizada", INFRA, "auto p = GPIO_NUM_18;"),
        ("test_sin_secretos", INFRA, 'constexpr char kWifiPassword[] = "hunter2hunter2";'),
        ("test_sin_secretos", INFRA, 'auto u = "mqtt://user:clave@broker";'),
        ("test_arbol_canonico", "lib/utils/x.cpp", ""),
        ("test_arbol_canonico", "src/salud/.gitkeep", ""),
        ("test_arbol_canonico", "src/salud/x.cpp", ""),
        ("test_arbol_canonico", "src/domain/salud/x.hpp", ""),
        ("test_arbol_canonico", "src/placa.old/x.cpp", ""),
        ("test_arbol_canonico", "src/config.example.hpp", ""),
        ("test_configuracion_centralizada", INFRA, '#include "secretos.example.hpp"'),
        (
            "test_sin_secretos",
            "src/secretos.example.hpp",
            'constexpr char kWifiPassword[] = "hunter2hunter2";',
        ),
    ],
)
def test_regla_rechaza(proyecto: Path, regla: str, rel: str, codigo: str) -> None:
    assert ejecutar(regla, proyecto) == []
    _escribir(proyecto, rel, codigo)
    errores = ejecutar(regla, proyecto)
    assert len(errores) == 1 and rel in errores[0]


@pytest.mark.parametrize(
    ("regla", "rel", "codigo"),
    [
        ("test_dependencias_de_capas", DOMINIO, "// #include <vector>\n#include <array>"),
        ("test_dependencias_de_capas", DOMINIO, '#include "otro/domain/x.hpp"'),
        ("test_dependencias_de_capas", INFRA, '#include "salud/adapters/x.hpp"\n#include <SPI.h>'),
        ("test_arbol_canonico", "src/placa/spi/bus.hpp", ""),
        ("test_arbol_canonico", "src/otro/domain/x.cpp", ""),
        (
            "test_sin_memoria_dinamica",
            DOMINIO,
            '// new\nauto s = "new"; struct A { A(A&) = delete; };',
        ),
        ("test_sin_memoria_dinamica", INFRA, "int* p = new int;"),
        ("test_sin_salida_directa", INFRA, "void f() { snprintf(b, 1, c); Serial.printf(c); }"),
        ("test_sin_esperas_bloqueantes", INFRA, "void f() { delayMicroseconds(5); }"),
        ("test_configuracion_centralizada", INFRA, "void f() { pinMode(pin_, OUTPUT); }"),
        (
            "test_sin_secretos",
            "src/secretos.hpp",
            'constexpr char kWifiPassword[] = "hunter2hunter2";',
        ),
        (
            "test_sin_secretos",
            "src/secretos.example.hpp",
            'constexpr char kWifiPassword[] = "";',
        ),
        ("test_arbol_canonico", "src/secretos.example.hpp", ""),
        ("test_reinicio_solo_en_la_raiz", "src/red.cpp", "void f() { ESP.restart(); }"),
        ("test_sin_secretos", INFRA, 'constexpr char kNvsKeyPassword[] = "pass";'),
    ],
)
def test_regla_acepta(proyecto: Path, regla: str, rel: str, codigo: str) -> None:
    _escribir(proyecto, rel, codigo)
    assert ejecutar(regla, proyecto) == []


def test_cabecera_y_pragma_once(proyecto: Path) -> None:
    rel = "src/salud/domain/x.hpp"
    (proyecto / rel).parent.mkdir(parents=True, exist_ok=True)
    (proyecto / rel).write_text("struct X {};\n", encoding="utf-8")
    assert len(ejecutar("test_cabecera_de_ruta", proyecto)) == 2


def test_secretos_debe_estar_ignorado(proyecto: Path) -> None:
    (proyecto / ".gitignore").write_text(".pio/\n", encoding="utf-8")
    assert any("secretos.hpp" in e for e in ejecutar("test_sin_secretos", proyecto))


def _exceptuar(raiz: Path, regla: str, ruta: str, issue: str) -> None:
    (raiz / "scripts/excepciones.py").write_text(
        "from types import SimpleNamespace\n"
        f"EXCEPCIONES = (SimpleNamespace(regla={regla!r}, ruta={ruta!r}, issue={issue!r}),)\n",
        encoding="utf-8",
    )


def test_excepcion_silencia_y_caduca(proyecto: Path) -> None:
    regla = "test_sin_memoria_dinamica"
    _exceptuar(proyecto, regla, DOMINIO, "https://github.com/o/r/issues/1")
    assert "borrala" in ejecutar(regla, proyecto)[0]
    _escribir(proyecto, DOMINIO, "int* p = new int;")
    assert ejecutar(regla, proyecto) == []
    assert verificar_excepciones(proyecto) == []


def test_excepcion_invalida(proyecto: Path) -> None:
    _exceptuar(proyecto, "test_inventado", DOMINIO, "pendiente")
    assert len(verificar_excepciones(proyecto)) == 2


def test_cada_regla_tiene_su_test() -> None:
    import test_architecture

    assert all(callable(getattr(test_architecture, regla)) for regla in SUITES)


# --- Diseño limpio y componentes Dios -----------------------------------------------------------


def test_plantilla_cumple_diseno_limpio(proyecto: Path) -> None:
    assert analizar_proyecto(proyecto) == []


@pytest.mark.parametrize(
    ("codigo", "esperado"),
    [
        ("class P { public: virtual int f() = 0; };\nclass A : public P {};", "GHOST_INTERFACE"),
        (
            "class A {}; class B : A {}; class C : B {}; class D : public n::C {};",
            "DEEP_INHERITANCE",
        ),
        ("int A::leer(int x, int y) { return b_.leer(x, y); }", "MIDDLE_MAN_METHOD"),
    ],
)
def test_diseno_limpio_detecta(proyecto: Path, codigo: str, esperado: str) -> None:
    _escribir(proyecto, INFRA, codigo)
    assert any(esperado in e for e in analizar_proyecto(proyecto))


def test_cabecera_sin_uso(proyecto: Path) -> None:
    _escribir(proyecto, "src/salud/domain/x.hpp", "#pragma once")
    assert [e.split("]")[0] for e in analizar_proyecto(proyecto)] == ["[UNREACHABLE_HEADER"]


def test_ejemplo_de_secretos_no_necesita_uso(proyecto: Path) -> None:
    _escribir(proyecto, "src/secretos.example.hpp", "#pragma once")
    assert analizar_proyecto(proyecto) == []


@pytest.mark.parametrize(
    "codigo",
    [
        "bool es_valida(float x) { return x > 0; }",
        "int es_valida(int n) { return n ? es_valida(n - 1) : 0; }",
        "bool Medidor::es_valida() const { return true; }",
        "bool es_valida(int);\nbool es_valida(int x) { return x; }  // es_valida(1)",
    ],
)
def test_funcion_sin_uso(proyecto: Path, codigo: str) -> None:
    _escribir(proyecto, DOMINIO, codigo)
    assert ["no la usa nadie" in e for e in analizar_proyecto(proyecto)] == [True]
    _escribir(proyecto, "test/test_salud/x_test.cpp", "void t() { es_valida(1); }")
    errores = analizar_proyecto(proyecto)
    assert len(errores) == 1 and "[UNUSED_FUNCTION]" in errores[0]
    assert "solo la usan las pruebas" in errores[0]


@pytest.mark.parametrize(
    "codigo",
    [
        "int f() { return 1; }\nstatic const int kX = f();",
        "int f() { return 1; }\nA::A() : x_(n::f()) {}\nclass A { A(); };",
        "void IRAM_ATTR f() {}\nstatic Tarea t{&f};",
        "int f() { return 1; }\n#define VALOR f()",
        "class P : public Print { size_t write(uint8_t c) override { return c; } };",
        "class C { C(); ~C(); bool operator==(const C& o) const { return true; } };\nC::C() {}\nC::~C() {}",
    ],
)
def test_funcion_en_uso(proyecto: Path, codigo: str) -> None:
    _escribir(proyecto, INFRA, codigo)
    assert analizar_proyecto(proyecto) == []


def test_archivo_grande_no_demora(proyecto: Path) -> None:
    lineas = "    x += 1;  // comentario\n" * 400
    _escribir(proyecto, INFRA, f"int f() {{\n{lineas}}}\nstatic const int kX = f();")
    inicio = time.perf_counter()
    assert analizar_proyecto(proyecto) == []
    assert time.perf_counter() - inicio < 2


def test_componentes_dios(proyecto: Path) -> None:
    assert not any(componentes_dios(scan_directory(proyecto)).values())
    ramas = "if (a && b) {}\n" * 6
    metodos = "".join(f"void m{i}();\n" for i in range(16))
    _escribir(
        proyecto, INFRA, f"void f() {{\n{ramas}}}\nclass G {{\n{metodos}}};\n" + "int x;\n" * 400
    )
    dios = componentes_dios(scan_directory(proyecto))
    assert {g: len(v) for g, v in dios.items()} == {"files": 1, "classes": 1, "functions": 1}


# --- Lectura léxica -----------------------------------------------------------------------------


def test_limpiar_conserva_lineas_y_borra_literales() -> None:
    codigo = 'int a = 1\'000; /* new\n */ auto s = R"x("new")x"; char c = \'"\'; // new'
    limpio = limpiar(codigo)
    assert "new" not in limpio and "int a = 1" in limpio and "char c" in limpio
    assert limpio.count("\n") == codigo.count("\n") and len(limpio) == len(codigo)


def test_includes() -> None:
    codigo = '#include <array>\n// #include "no.h"\n#  include "domain/a.hpp"\n'
    assert includes(codigo) == [("array", True, 1), ("domain/a.hpp", False, 3)]


def test_analizar_reconoce_construcciones_de_cpp() -> None:
    codigo = """
#define M(x) { x }
namespace a::b {
enum class E : int { X, Y };
constexpr int kTabla[] = {1, 2};
template <typename T>
class Cola final : public Base<T>, private n::Otra {
public:
    explicit Cola(int n = {}) : n_{n}, m_(2) { iniciar(); }
    virtual ~Cola() = default;
    virtual int leer() const = 0;
    bool operator==(const Cola& o) const { return n_ == o.n_; }
private:
    int n_{0};
};
auto Cola::usar(int x) const noexcept -> int {
    auto g = [&](int y) { return y; };
    if (x) { return g(x); }
    return 0;
}
}  // namespace a::b
extern "C" void app_main() { while (true) {} }
"""
    clases, funciones = analizar(codigo)
    assert [(c.nombre, c.bases, c.metodos, c.abstracta) for c in clases] == [
        ("Cola", ["Base", "Otra"], 4, True)
    ]
    assert [f.nombre for f in funciones] == ["Cola", "operator==", "Cola::usar", "app_main"]
    assert funciones[2].lineas == 5
