# SRS-SPECS: {nombre_del_equipo_o_proyecto} — Single Source of Truth (SSOT) & Especificación del Firmware

> **Documento:** `srs-spec-firmware-arduino.md`  
> **Versión:** `{version_documento_ej_1_0_0}`  
> **Estado:** `{borrador_en_revision_aprobado}`  
> **Fecha:** `{fecha_actual_o_release}`  
> **Autor(es):** `{autor_o_equipo_responsable}`  
> **Repositorio / Módulo:** `{organizacion_o_usuario}/{nombre_del_repositorio}`  

> 💡 **Acompañamiento Pedagógico:** Antes de completar esta plantilla, se recomienda consultar la [Guía de Andamiaje Pedagógico y Metacognición](../docs/guia-andamiaje-proyectos.md).

---

## 1. Contexto Estratégico & Propuesta de Valor

### 1.1. Foco Estratégico & Alcance
* **Mercado Objetivo:** `{definicion_de_industria_o_nicho_objetivo}`.
* **Buyer Persona (Decisor / Cliente Ideal):** `{perfil_del_comprador_o_tomador_de_decision}`.
* **User Persona (Instalador / Operador):** `{perfil_de_quien_instala_y_de_quien_usa_el_equipo}`.
* **Entorno de Instalación:** `{ej_tablero_electrico_interior_0_a_50_C_con_WiFi_inestable}`.
* **Fuera de Alcance (*Out of Scope*):** `{funciones_excluidas_en_esta_etapa}`.

### 1.2. Pilares de Valor de la Solución
| Pilar | Enfoque | Implementación en este Equipo |
| :--- | :--- | :--- |
| **1. Activos & Entorno Operativo** | Sensores, actuadores y señales que toca el equipo. | `{magnitudes_medidas_y_elementos_controlados}` |
| **2. Software & Lógica de Negocio** | Muestreo, cálculo, decisión local y comunicación. | `{flujo_desde_la_senal_hasta_la_nube}` |
| **3. Impacto Económico & ROI** | Ahorro, prevención de fallas o reemplazo de un equipo más caro. | `{impacto_economico_esperado}` |

### 1.3. Hardware
| Elemento | Definición |
| :--- | :--- |
| **Módulo** | `{ej_ESP32_WROOM_32}`, `{flash_MB}` MB de flash, `{psram_MB_o_sin_PSRAM}` |
| **Alimentación** | `{ej_fuente_220VAC_a_5VDC_o_bateria}` |
| **Periféricos** | `{periferico}` por `{bus_ej_SPI_I2C_UART}`, pines `{pines}` |
| **Esquemático** | `{link_o_ruta_al_esquematico_y_revision_de_placa}` |

### 1.4. Coordinación Operativa, Roles & Seguridad
* **Responsable técnico:** `{responsable_tecnico}`.
* **Normativas y seguridad eléctrica:** `{normativas_aislacion_y_habilitaciones}`.
* **Hardware y agentes de IA:** un agente no graba, borra ni conecta placas sin autorización explícita de una persona. Con tensión peligrosa presente, los pasos físicos los hace solo una persona habilitada. Las órdenes que escriben eFuses son irreversibles y nunca las ejecuta un agente.

---

## 2. Modelo de Negocio Canvas (BMC de 9 Bloques) & Gobernanza

### 2.1. Matriz del Business Model Canvas
| Bloque Canvas | Definición Estratégica | Componentes Clave en el Equipo |
| :--- | :--- | :--- |
| **1. Socios Clave (KP)** | `{fabricantes_de_placas_distribuidores_integradores}` | `{modulos_y_servicios_de_terceros}` |
| **2. Actividades Clave (KA)** | `{desarrollo_ensayo_instalacion_soporte}` | `{casos_de_uso_principales}` |
| **3. Recursos Clave (KR)** | `{algoritmos_disenos_bancos_de_prueba}` | `{firmware_y_datos_de_calibracion}` |
| **4. Propuesta de Valor (VP)** | `{beneficio_unico_para_el_cliente}` | `{mediciones_alarmas_o_control}` |
| **5. Relación con Clientes (CR)** | `{instalacion_asistida_soporte_remoto}` | `{diagnostico_remoto_y_OTA}` |
| **6. Canales de Distribución (CH)** | `{venta_directa_instaladores}` | `{aprovisionamiento_en_campo}` |
| **7. Segmentos de Clientes (CS)** | `{tipos_de_clientes}` | `{variantes_de_equipo}` |
| **8. Estructura de Costos (CS)** | `{costo_de_materiales_ensayo_conectividad}` | `{memoria_consumo_y_trafico}` |
| **9. Fuentes de Ingresos (RS)** | `{venta_del_equipo_abono_de_servicio}` | `{telemetria_o_funciones_por_abono}` |

### 2.2. Organigrama Operativo / Gobernanza de Agentes IA (Opcional)
* **`agente-core-dominio`:** Reglas de negocio en `domain` y `application`, con sus pruebas en la PC.
* **`agente-drivers`:** Periféricos y comunicaciones en `src/placa/`.
* **`agente-qa-calidad`:** Guantelete, pruebas en la PC y compilación.
* **Persona responsable:** Toda prueba en placa y toda publicación de una versión.

---

## 3. Especificación de Requisitos de Software (SRS)

### 3.1. Requisitos Funcionales (FR)
* **FR-01 - Adquisición:** El equipo debe leer `{magnitud}` cada `{periodo_ms}` ms y descartar las lecturas inválidas según `{criterio_checksum_rango}`.
* **FR-02 - Decisión local:** El equipo debe `{accion}` cuando `{condicion}`, aun sin conexión.
* **FR-03 - Telemetría:** El equipo debe publicar `{datos}` por `{protocolo_ej_MQTT_sobre_TLS}` cada `{periodo_s}` s.
* **FR-04 - Operación sin conexión:** Sin red, el equipo debe conservar `{cantidad}` lecturas y, al llenarse, `{descartar_las_mas_viejas_o_dejar_de_guardar}`.
* **FR-05 - Aprovisionamiento:** El instalador debe poder cargar las credenciales por `{metodo_ej_BLE_o_portal_WiFi}`, sin recompilar.
* **FR-06 - Actualización remota (OTA):** El equipo debe aceptar solo imágenes `{firmadas_o_por_TLS}` y volver a la versión anterior si la nueva no supera su autodiagnóstico.
* **FR-07 - Reporte de salud:** El equipo debe informar cada `{periodo_s}` s su nivel de salud, tiempo encendido y heap libre. La plantilla ya lo incluye, por consola.
* **FR-08 - `{nombre_requisito_especifico}`:** El equipo debe `{accion_y_resultado_esperado}`.

### 3.2. Requisitos No Funcionales (NFR)
* **NFR-01 - Tiempo de respuesta:** Desde `{evento}` hasta `{accion}` pasan como máximo `{ms}` ms, medidos en la placa.
* **NFR-02 - Memoria:** Heap libre mínimo de `{bytes}` bytes tras `{horas}` h de marcha, y al menos `{bytes}` bytes sin usar en la pila de cada tarea (`uxTaskGetStackHighWaterMark`).
* **NFR-03 - Recuperación:** Tras un corte de energía, el equipo opera en menos de `{segundos}` s, sin intervención y con las salidas en `{estado_seguro}` hasta entonces.
* **NFR-04 - Reconexión:** Reintentos de red con espera creciente, hasta `{segundos}` s entre intentos, sin detener la adquisición.
* **NFR-05 - Consumo:** Como máximo `{mA}` mA promedio en `{modo}`.
* **NFR-06 - Seguridad:** TLS con verificación de certificado y credenciales únicas por equipo. En producción, `{definir_secure_boot_y_cifrado_de_flash}`.
* **NFR-07 - Tamaño:** La imagen deja libre al menos el `{porcentaje}`% de su partición OTA.
* **NFR-08 - Conformidad Arquitectónica:** 100% del Guantelete en cada commit.

---

## 4. Stack Tecnológico, Arquitectura Limpia & Convenciones (CONVENTIONS)

### 4.1. Stack Tecnológico Base
* **Lenguaje:** C++17, el estándar más nuevo que admite el compilador de la plataforma fijada.
* **Framework:** Arduino para ESP32, con PlatformIO. La versión de la plataforma se fija en `platformio.ini`.
* **Arquitectura:** Clean Architecture organizada **por módulo** (*package by feature*): primero de qué trata el código y, adentro, sus capas.
* **Configuración:** `src/config.hpp` para parámetros y pines; NVS (`Preferences`) para credenciales y datos por equipo.
* **Pruebas en la PC:** GoogleTest sobre las capas puras, con AddressSanitizer y UBSan (`pio test -e native`).
* **Validadores:** Python 3.10+ sin dependencias.
* **Formato y análisis estático:** clang-format y clang-tidy.

### 4.2. Estructura Canónica de Directorios

```
.
├── platformio.ini                               # Entornos: esp32 (placa), native y cobertura (PC)
├── run.sh                                       # test, gauntlet, audit, lint, format, build, flash, monitor
├── src/                                         # Única raíz de código: los includes parten de acá
│   ├── main.cpp                                 # setup() y loop(): crea los objetos, los conecta y reparte el tiempo
│   ├── config.hpp                               # Parámetros y pines de la placa
│   ├── secretos.example.hpp                     # (Cuando aplique) Modelo de secretos.hpp, con valores vacíos
│   ├── secretos.hpp                             # (Cuando aplique) Credenciales de desarrollo (NUNCA en git)
│   ├── {modulo}/                                # De qué trata: medicion, telemetria, conexion...
│   │   ├── domain/                              # Reglas de negocio puras y ports.hpp
│   │   ├── application/                         # Casos de uso: {verbo}.hpp y {verbo}.cpp
│   │   └── adapters/                            # Traducciones (tramas, JSON), sin Arduino
│   └── placa/                                   # Lo único que usa Arduino: drivers, red, NVS
│       └── {tecnologia}/                        # (Cuando haya varios archivos por tecnología) spi, mqtt...
├── test/
│   └── test_{modulo}/                           # Un programa de pruebas por módulo, en la PC
│       ├── main.cpp
│       └── {nombre}_test.cpp
└── scripts/
    ├── cpp_lexico.py                            # Lectura léxica de C++, común a los validadores
    ├── test_architecture.py                     # Guantelete de Restricciones
    ├── test_god_components.py
    ├── test_clean_design.py
    ├── excepciones.py                           # Excepciones declaradas (regla 10)
    └── tests/                                   # Pruebas de los validadores
```

El árbol indica **dónde va cada cosa**, no qué debe existir: no se crean carpetas vacías ni `.gitkeep`.

#### Módulos y capas
Las carpetas de `src/` cuentan qué hace el equipo. Un **módulo** reúne lo que cambia junto; una **capa** dice qué papel cumple cada archivo dentro de él. Se crean solo las capas que el módulo necesita.

`placa/` es la capa de infraestructura, común a todos los módulos: el WiFi, el bus SPI y la NVS son uno solo por equipo.

El espacio de nombres sigue a la carpeta: `src/salud/domain/` es `salud::domain`, y `src/placa/`, `placa`.

#### Qué va en cada capa

| Capa | Contiene | Ejemplo |
| :--- | :--- | :--- |
| `domain` | Reglas y conceptos del negocio. Interfaces hacia el exterior en `ports.hpp`, con sufijo `Gateway` o `Repository`. | `evaluar_estado()`, `SistemaGateway` |
| `application` | Un caso de uso por clase, con `execute()`. Recibe los puertos por constructor. | `EvaluarSaludUseCase` |
| `adapters` | Traducciones puras: tramas binarias, JSON, comandos. Un protocolo se decodifica acá; el bus que lo transporta está en `placa`. | `formatear_json()` |
| `placa` | Implementa los puertos con Arduino y sus librerías. Sin reglas de negocio. | `ArduinoSistemaGateway` |
| Raíz (`src/main.cpp`) | Composición, configuración y reparto del tiempo. | `setup()`, `loop()` |

**Criterio práctico:** lo que se puede probar sin placa va en una capa pura. `placa` queda lo más fina posible, porque es lo único que exige hardware para probarse.

### 4.3. Configuración, Secretos & Logging
* **Parámetros y pines:** constantes en `src/config.hpp`. Solo `src/main.cpp` lo incluye; los demás reciben el valor por constructor o `Request`.
* **Credenciales en desarrollo:** `src/secretos.hpp`, excluido de git. Se versiona `src/secretos.example.hpp` con los mismos nombres y valores vacíos (`""`), para copiarlo en un clon nuevo. El código incluye solo `secretos.hpp`: si falta, la compilación falla en vez de grabar credenciales vacías.
* **Credenciales en producción y datos por equipo** (WiFi, certificados, calibración): en NVS con `Preferences`, cargados en el aprovisionamiento (FR-05). Nunca en los mensajes de consola.
* **Mensajes:** `Serial` o `log_e`/`log_w`/`log_i`, solo en `placa` y en la raíz. Las capas puras devuelven un resultado y quien llama decide si lo informa.

### 4.4. Las Reglas Innegociables de Arquitectura

1. **Dependencias hacia adentro:**
   * `domain` no depende de nadie; `application`, de `domain`; `adapters`, de ambas; `placa`, de las tres. `src/main.cpp` conecta todo.
   * Vale también entre módulos: `telemetria/adapters` puede usar `medicion/domain`. Dos módulos no se incluyen mutuamente.
   * Los includes se escriben desde `src/` (`"salud/domain/ports.hpp"`), nunca con `../`.
2. **Capas puras sin Arduino:**
   * `domain`, `application` y `adapters` solo incluyen una lista cerrada de cabeceras estándar. La compilación para la PC excluye `placa/`, así que un módulo que use Arduino no compila. Por eso se prueban sin equipo, y por eso sobreviven a un cambio de framework (ver 4.5).
3. **Sin memoria dinámica en las capas puras:**
   * Ni `new` ni `malloc`, ni tipos que reservan heap (`String`, `std::string`, `std::vector`, `std::function`). Se usan `std::array` y `std::string_view`. En un equipo que corre meses, la fragmentación del heap termina en un reinicio.
   * `placa` puede reservar en el arranque; en régimen, evita hacerlo.
4. **Configuración y pines en la raíz:**
   * Los números de pin se definen en `config.hpp` y llegan a los drivers por constructor. Cambiar de placa no toca los drivers.
5. **Cero secretos en el repositorio:** ver 4.3.
6. **Los errores se informan, no reinician:**
   * `ESP.restart()` y `abort()` solo en `src/main.cpp`. El resto devuelve el error (`bool`, `std::optional` o un `enum` de resultado).
   * Toda función que puede fallar lleva `[[nodiscard]]`.
7. **Mensajes solo por `Serial` o `log_x`:** sin `printf` ni `std::cout`.
8. **`loop()` nunca se bloquea:**
   * Sin `delay()`: cada actividad compara `millis()` con su última ejecución, con resta sin signo (`ahora - ultimo >= periodo`), que sigue funcionando cuando el contador vuelve a cero.
   * Toda espera de red o de bus tiene un límite de tiempo menor que el del watchdog (5 s por defecto). Cuenta la **suma** de las esperas posibles en una vuelta de `loop()`.
   * **Las librerías de red suelen superar ese límite.** Con Arduino-ESP32 2.0.14 y PubSubClient 2.8: `connect()` espera hasta 3 s la conexión TCP y 15 s la respuesta del broker, y `publish()` puede esperar 10 s si el broker deja de responder con el WiFi conectado (`WiFiClient::write()`, sin parámetro para acortarlo). El DNS y la negociación TLS se suman.
   * Por eso, un equipo con red la atiende en una tarea FreeRTOS propia, única dueña del cliente. `loop()` le entrega los datos por una cola de tamaño fijo y no espera si está llena.
   * `enableLoopWDT()` en `setup()`: si `loop()` se cuelga, el equipo se reinicia.
   * Una interrupción solo levanta un aviso (`volatile bool` o `std::atomic`) que atiende `loop()`: no imprime, no reserva memoria y no calcula.
9. **Trazabilidad:** la primera línea de cada archivo C++ es su ruta relativa (`// src/...`) y cada `.hpp` declara `#pragma once`.
10. **Árbol canónico y excepciones declaradas:**
    * Todo archivo de `src/` y `test/` coincide con el árbol de 4.2.
    * Una excepción se declara en `scripts/excepciones.py` con regla, ruta, motivo e issue. Cuando deja de hacer falta, el guantelete exige borrarla.

De la regla 8 solo se valida la ausencia de `delay()`; el resto, incluidas las esperas de red, el `[[nodiscard]]` de la 6 y la dependencia mutua entre módulos **no tienen validador automático** y se comprueban en la revisión.

### 4.5. Camino a ESP-IDF

Arduino es el punto de partida: menos conceptos nuevos a la vez y más ejemplos disponibles. Arduino para ESP32 corre sobre ESP-IDF, así que lo aprendido sirve.

**Conviene pasar cuando** el producto necesite algo de esto:
* Arranque seguro, cifrado de flash o control fino de particiones y OTA.
* Varias tareas con prioridades y tiempos garantizados.
* Bajo consumo ajustado, o reducir el tamaño quitando lo que no se usa.
* Una función de ESP-IDF que la versión fijada de Arduino no trae.

**Qué cambia:**

| Hoy, con Arduino | Con ESP-IDF |
| :--- | :--- |
| `domain`, `application`, `adapters` y sus pruebas | Iguales |
| `setup()` y `loop()` | `app_main()` y una tarea por actividad |
| `Serial` | `ESP_LOGx` |
| `src/config.hpp` | Kconfig y `sdkconfig.defaults` |
| `Preferences` | API de NVS |
| `SPI.h`, `WiFi.h`, `PubSubClient` | `esp_driver_spi`, `esp_wifi`, `esp-mqtt` |
| `platformio.ini` | `CMakeLists.txt` e `idf.py` |

### 4.6. Adoptar la plantilla en un proyecto Arduino existente
1. Copiar los validadores con `init.sh firmware . --upgrade`.
2. Elegir los módulos por lo que hace el equipo, no por la tecnología.
3. Mover a `adapters` la decodificación de tramas y el armado de JSON, con pruebas en la PC.
4. Mover los cálculos y decisiones a `domain` y `application`.
5. Dejar en `placa` lo que usa `SPI`, `WiFi` u otra librería de Arduino.
6. Reemplazar los simuladores con `#if USE_MOCK` por dobles de prueba en `test/`.

**Desde la versión anterior de esta plantilla** (`lib/{capa}/include/{capa}/{contexto}/`): mover cada archivo a `src/{modulo}/{capa}/`, y `infrastructure` a `src/placa/`; actualizar includes, espacios de nombres y la primera línea; en `platformio.ini`, reemplazar `lib_ignore` por `test_build_src` y `build_src_filter`.

---

## 5. Gobernanza Normativa, Calidad & Matriz de Pruebas

### 5.1. Alcance de los Validadores
Los validadores leen C++ de forma **léxica**, no con un compilador: no expanden macros ni resuelven plantillas. Se complementan con la compilación en la PC, donde `Arduino.h` no existe, y con clang-tidy.

### 5.2. Baterías del Guantelete (`scripts/test_architecture.py`)
| Test | Regla |
| :--- | :--- |
| `test_dependencias_de_capas` | 1, 2 y 3 |
| `test_includes_absolutos` | 1 |
| `test_sin_memoria_dinamica` | 3 |
| `test_configuracion_centralizada` | 4 |
| `test_sin_secretos` | 5 |
| `test_reinicio_solo_en_la_raiz` | 6 |
| `test_sin_salida_directa` | 7 |
| `test_sin_esperas_bloqueantes` | 8 |
| `test_cabecera_de_ruta` | 9 |
| `test_arbol_canonico`, `test_excepciones_validas` | 10 |

Además, `test_god_components.py` limita el tamaño (400 líneas por archivo, 15 métodos o 250 líneas por clase, 60 líneas o complejidad 10 por función) y `test_clean_design.py` detecta interfaces sin segunda implementación, métodos pasamanos, herencia profunda, cabeceras sin uso y funciones que producción no usa, aunque tengan pruebas.

### 5.3. Matriz de Verificación
| Nivel | Comando | Necesita | Criterio |
| :--- | :--- | :--- | :--- |
| Arquitectura | `./run.sh gauntlet` | Python | 0 violaciones |
| Diseño y tamaño | `./run.sh audit` | Python | 0 violaciones |
| Pruebas en la PC | `./run.sh test` | PlatformIO y g++ | 100% en verde |
| Cobertura de capas puras | `pio test -e cobertura` y `gcovr` | PlatformIO y gcovr | ≥ 85% de líneas |
| Formato y análisis | `./run.sh lint` | clang-format y clang-tidy | 0 avisos |
| Compilación | `./run.sh build` | PlatformIO | Compila y cumple NFR-07 |
| Prueba en placa | `{procedimiento_de_prueba_en_banco}` | Placa y persona responsable | FR y NFR medidos en hardware |
| Larga duración | `{horas}` h de marcha continua | Placa | NFR-02 sin reinicios |

Los primeros seis niveles corren en CI y no reemplazan a los dos últimos: tiempos, consumo y señales solo se comprueban en la placa.

En equipos con poca memoria, `JOBS=1 ./run.sh build` compila con un solo hilo.

### 5.4. Commits Atómicos (Conventional Commits)
* Una unidad lógica por commit, con el guantelete y las pruebas en verde.
* Estructura: `<tipo>(<alcance>): <descripción>`, con `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf` o `style`.
* Si el mensaje necesita una "y", son dos commits.
