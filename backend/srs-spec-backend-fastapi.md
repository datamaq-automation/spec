# SRS-SPECS: {nombre_del_sistema_o_proyecto} — Single Source of Truth (SSOT) & Especificación del Sistema

> **Documento:** `srs-spec-backend-fastapi.md`  
> **Versión:** `{version_documento_ej_1_0_0}`  
> **Estado:** `{borrador_en_revision_aprobado}`  
> **Fecha:** `{fecha_actual_o_release}`  
> **Autor(es):** `{autor_o_equipo_responsable}`  
> **Repositorio / Módulo:** `{organizacion_o_usuario}/{nombre_del_repositorio}`  

> 💡 **Acompañamiento Pedagógico:** Antes de completar esta plantilla, se recomienda consultar la [Guía de Andamiaje Pedagógico y Metacognición](../docs/guia-andamiaje-proyectos.md) para reflexionar sobre los problemas de negocio, casos de borde y evitar la sobreingeniería.

---

## 1. Contexto Estratégico & Propuesta de Valor

### 1.1. Foco Estratégico & Alcance
* **Mercado Objetivo:** `{definicion_de_industria_o_nicho_objetivo}`.
* **Buyer Persona (Decisor / Cliente Ideal):** `{perfil_del_comprador_o_tomador_de_decision}`.
* **User Persona (Operador / Usuario Final):** `{perfil_del_usuario_final_u_operador_del_sistema}`.
* **Alcance Geográfico & Modalidad:** `{ej_Servicio_cloud_global_o_despliegue_on_premise_hibrido}`.
* **Fuera de Alcance (*Out of Scope*):** `{lista_de_elementos_o_features_excluidas_en_esta_etapa}`.

### 1.2. Pilares de Valor de la Solución
| Pilar | Enfoque | Implementación en este Sistema |
| :--- | :--- | :--- |
| **1. Activos & Entorno Operativo** | Infraestructura física, dispositivos, hardware o fuentes de datos base. | `{descripcion_interaccion_con_activos_o_dispositivos}` |
| **2. Software & Lógica de Negocio** | Captura, procesamiento en tiempo real, persistencia y APIs. | `{descripcion_del_flujo_de_datos_api_o_interfaz}` |
| **3. Impacto Económico & ROI** | Optimización de costos, generación de ingresos o eficiencia operativa. | `{descripcion_del_impacto_economico_o_ahorro_esperado}` |

### 1.3. Coordinación Operativa, Roles & Seguridad
* **Liderazgo Técnico / Responsable:** `{responsable_tecnico_o_lead_developer}`.
* **Ventanas Operativas & Disponibilidad:** `{restricciones_horarias_y_ventanas_de_mantenimiento_o_soporte}`.
* **Habilitaciones, Normativas & Seguridad:** `{certificaciones_normativas_legales_y_requisitos_de_acceso}`.

---

## 2. Modelo de Negocio Canvas (BMC de 9 Bloques) & Gobernanza

### 2.1. Matriz del Business Model Canvas
| Bloque Canvas | Definición Estratégica | Componentes Clave en el Software |
| :--- | :--- | :--- |
| **1. Socios Clave (KP)** | `{alianzas_proveedores_cloud_o_integradores_externos}` | `{integraciones_apis_o_pasarelas_asociadas}` |
| **2. Actividades Clave (KA)** | `{procesamiento_core_desarrollo_soporte_operaciones}` | `{servicios_y_casos_de_uso_principales}` |
| **3. Recursos Clave (KR)** | `{algoritmos_propiedad_intelectual_bases_de_datos_servidores}` | `{infraestructura_y_modelos_de_datos}` |
| **4. Propuesta de Valor (VP)** | `{beneficio_unico_que_resuelve_el_problema_del_cliente}` | `{endpoints_publicos_dashboards_o_servicios}` |
| **5. Relación con Clientes (CR)** | `{automatizada_autoservicio_soporte_dedicado_alertas}` | `{notificadores_webhooks_email_mensajeria}` |
| **6. Canales de Distribución (CH)** | `{web_api_rest_mobile_brokers_de_mensajeria}` | `{routers_fastapi_controladores_y_suscriptores}` |
| **7. Segmentos de Clientes (CS)** | `{tipos_de_clientes_o_audiencias_objetivo}` | `{roles_rbac_y_politicas_de_autorizacion}` |
| **8. Estructura de Costos (CS)** | `{costos_cloud_licencias_mantenimiento_procesamiento}` | `{optimizacion_de_consultas_y_eficiencia_de_recursos}` |
| **9. Fuentes de Ingresos (RS)** | `{suscripcion_saas_pago_por_uso_licencias_servicios}` | `{pasarelas_de_pago_o_gestion_de_suscripciones}` |

### 2.2. Organigrama Operativo / Gobernanza de Agentes IA (Opcional)
* **`agente-orquestador` / `agente-lead`:** Gobernanza general, alineación técnica y resolución de conflictos entre módulos.
* **`agente-core-dominio`:** Supervisión de la lógica de negocio pura, entidades y reglas de dominio.
* **`agente-integraciones-api`:** Gestión de endpoints, controladores, validación de schemas y contratos externos.
* **`agente-persistencia-datos`:** Modelado de datos, migraciones, optimización de queries y repositorios.
* **`agente-qa-calidad`:** Validación continua del Guantelete de Restricciones (`test_architecture.py`), Pyright y tests.

### 2.3. Escalera de Valor / Modelo de Conversión
* **Nivel de Entrada (*Lead Magnet* / Tier Gratuito):** `{ej_Demo_publica_tier_gratuito_o_herramienta_de_evaluacion}`.
* **Servicio Core (*Core Offering*):** `{ej_Plataforma_principal_funcionalidades_core_o_servicio_profesional}`.
* **Nivel Avanzado (*Enterprise* / Retención):** `{ej_SLA_dedicado_analitica_avanzada_soporte_24_7}`.

---

## 3. Especificación de Requisitos de Software (SRS)

### 3.1. Requisitos Funcionales (FR)
* **FR-01 - Ingesta y Validación de Datos:** El sistema debe procesar eventos/solicitudes de `{fuente_de_entrada}` validando estrictamente los schemas mediante Pydantic v2.
* **FR-02 - Persistencia Transaccional:** El sistema debe almacenar las transacciones en `{motor_bd_ej_PostgreSQL_MySQL_SQLite}` mediante el patrón Repository tipado.
* **FR-03 - Emisión de Eventos y Notificaciones:** El sistema debe emitir alertas/eventos asíncronos vía `{canales_ej_Webhooks_SMTP_MessageBroker}` cuando `{condicion_disparadora}`.
* **FR-04 - Control de Acceso y Autorización:** El sistema debe restringir el acceso a los recursos mediante `{modelo_seguridad_ej_JWT_OAuth2_API_Keys}` y permisos basados en roles (`{roles_del_sistema}`).
* **FR-05 - Seguridad y Anti-Abuso:** El sistema debe implementar rate limiting, sanitización estricta de entradas y mitigación de vulnerabilidades OWASP (SQLi, XSS, SSRF).
* **FR-06 - `{nombre_requisito_especifico_1}`:** El sistema debe `{descripcion_de_accion_y_resultado_esperado}`.
* **FR-07 - `{nombre_requisito_especifico_2}`:** El sistema debe `{descripcion_de_accion_y_resultado_esperado}`.

### 3.2. Requisitos No Funcionales (NFR)
* **NFR-01 - Latencia y Rendimiento:** La latencia p95 en lecturas debe ser inferior a `{latencia_maxima_ms}` ms bajo condiciones normales de operación.
* **NFR-02 - Concurrencia & Throughput:** Capacidad para procesar `{rps_o_mensajes_por_segundo}` `{solicitudes_o_mensajes_por_segundo}` concurrentes sin degradación.
* **NFR-03 - Disponibilidad & Resiliencia:** SLA objetivo del `{sla_porcentaje_ej_99_9}`% con reconexión automática y degradación elegante ante caídas de dependencias externas.
* **NFR-04 - Seguridad y Cifrado:** Cifrado en tránsito (TLS 1.3) y en reposo para datos sensibles; gestión de secretos aislada vía variables de entorno (`.env` protegido por `.gitignore`).
* **NFR-05 - Conformidad Arquitectónica:** 100% de cumplimiento en pruebas automáticas del Guantelete AST (`tests/test_architecture.py`) en cada commit o PR.

---

## 4. Stack Tecnológico, Arquitectura Limpia & Convenciones (CONVENTIONS)

### 4.1. Stack Tecnológico Base
* **Lenguaje:** Python 3.10+ (Tipado estricto con `typing`, `Annotated`, `dataclasses`).
* **Arquitectura:** Clean Architecture Canónica (4 Círculos de Uncle Bob) + Screaming DDD.
* **Framework Web:** FastAPI (asíncrono, OpenAPI autodocumentado).
* **Validación & Schemas:** Pydantic v2 (`BaseModel`, `Field`, `ConfigDict`).
* **Configuración Centralizada:** `pydantic-settings` (`BaseSettings`, `SettingsConfigDict`).
* **ORM & Persistencia:** `{reemplazar_orm_ej_SQLAlchemy_2_0_SQLModel}` con soporte asíncrono.
* **Broker & Mensajería (Opcional):** `{reemplazar_broker_ej_MQTT_Kafka_RabbitMQ_Redis}` con `{driver_broker_ej_aiokafka_paho_redis_asyncio}`.
* **Estilos (Opcional):** CSS plano, sin preprocesadores ni paso de build (ver "Estilos CSS").
* **JavaScript del sitio (Opcional):** módulos ES sin build, para el sitio que sirve el backend. Una aplicación frontend con framework y build (Vue, Vite, TypeScript) es otro proyecto y se rige por [`srs-spec-frontend-vue-vite.md`](../frontend/srs-spec-frontend-vue-vite.md). Node solo en desarrollo y CI, para eslint y `node --test` (ver "JavaScript del sitio").
* **Scripts (Opcional):** Bash solo para orquestar comandos externos, con shellcheck obligatorio (ver "Scripts de shell").
* **Plantillas (Opcional):** Jinja2 para todo HTML o texto que arme el backend: un sitio estático, generado antes del despliegue, y correos o informes, renderizados en ejecución. Nunca como respuesta de una ruta (ver "Plantillas con Jinja2").
* **Testing:** Pytest (`pytest-asyncio`, `httpx`).
* **Linters & Tipado:** Ruff y Pyright (modo estricto).

### 4.2. Estructura Canónica de Directorios (Screaming DDD + Clean Architecture)

```
.
├── .env                                         # Variables de entorno secretas (NUNCA en git)
├── .env.example                                 # Plantilla canónica de variables de entorno
├── .gitignore                                   # Exclusiones estándar (ignora .env, __pycache__, .venv, tmp/)
├── README.md                                    # Qué es, cómo se arranca y dónde está la documentación (ver "Documentación")
├── AGENTS.md                                    # Instrucciones para agentes (única fuente; CLAUDE.md solo remite acá)
├── {CONTRIBUTING|SECURITY|CHANGELOG}.md         # (Cuando aplique)
├── docs/                                        # Documentación vigente, por tipo
│   ├── README.md                                # Índice: un link a cada documento
│   ├── srs-spec-{proyecto}.md                   # SRS del proyecto, hecho con esta plantilla
│   ├── guias/                                   # Cómo hacer algo: {tarea}.md
│   ├── referencia/                              # Cómo es algo: {tema}.md
│   ├── decisiones/                              # ADR que no se editan: {NNN}-{tema}.md
│   └── specs/                                   # Especificaciones de features: {tema}.md
├── tmp/                                         # Temporales: {tarea}/{documento}.md (NUNCA en git)
│
├── data/                                        # Fuentes de verdad estáticas y versionadas (ver reglas 3 y 4)
│   ├── {tema}.yaml                              # Catálogos y parámetros del negocio (ej. catalogo.yaml)
│   └── sitio/                                   # Textos editoriales de cada página: {pagina}.yaml
├── scripts/                                     # Desarrollo, CI y operación desde la máquina local (ver "Scripts de shell")
│   ├── lib/                                     # Funciones compartidas: se cargan con source
│   ├── {nombre}.sh                              # Orquesta comandos externos; la lógica va en infrastructure/cli/
│   └── node/                                    # package.json (solo devDependencies) y eslint.config.mjs
├── deploy/                                      # Lo que se instala o corre en el servidor: instalar.sh, systemd, vhost, sudoers
│   └── {archivo}.ejemplo                        # Configuración con marcadores; la real vive en el servidor
├── .githooks/                                   # Hooks de git (core.hooksPath .githooks)
├── run.sh                                       # Arranque local
├── modelos/                                     # Modelos binarios (ignorado en git)
├── samples/                                     # Muestras con datos sensibles (ignorado en git)
│
├── templates/                                   # Plantillas Jinja2; solo las carga infrastructure/plantillas/
│   ├── sitio/                                   # Sitio estático: se renderiza antes del despliegue
│   │   ├── base.html.j2                         # Esqueleto común: <head>, header, footer y bloques
│   │   ├── pages/                               # Una plantilla por página publicada
│   │   │   └── {pagina}.html.j2                 # {% extends "sitio/base.html.j2" %} → public/{pagina}.html
│   │   ├── sections/                            # Partes de una página, incluidas con {% include %}
│   │   │   └── {seccion}.html.j2
│   │   └── components/                          # Macros usadas por 2 o más secciones o páginas
│   │       └── {componente}.html.j2             # {% macro {nombre}(...) %}
│   └── {tipo_de_salida}/                        # Salidas en ejecución (ej. correos/, informes/)
│       ├── _tokens.j2                           # (Correos HTML) Valores de estilo para los style= inline
│       └── {nombre}.{html|txt}.j2               # La renderiza un gateway con los datos del caso de uso
├── static/                                      # Activos escritos a mano; se publican en la URL /{prefijo_activos}/
│   ├── css/                                     # CSS plano, sin build (ver "Estilos CSS")
│   │   ├── tokens.css                           # Solo variables, modo oscuro y @font-face
│   │   ├── {componente}.css                     # Componente usado en 2 o más páginas
│   │   └── {pagina}.css                         # Estilos propios de una página
│   ├── js/                                      # Módulos ES sin build (ver "JavaScript del sitio")
│   │   ├── compartido/                          # Lo que usan 2 o más módulos
│   │   └── {modulo}/                            # Un tema del sitio (ej. cotizacion/)
│   │       ├── arranque.js                      # Punto de entrada: lee la configuración y conecta dominio y vista
│   │       ├── dominio.js                       # Lógica pura, sin DOM (se prueba con node --test)
│   │       └── vista.js                         # Lectura y cambios del DOM
│   ├── fonts/                                   # Cada fuente con su licencia al lado
│   └── img/
├── public/                                      # Raíz web: el servidor la sirve tal cual
│   ├── {pagina}.html                            # GENERADO desde templates/sitio/pages/ (no se edita a mano)
│   ├── {archivo_raiz}                           # Escritos a mano: lo que debe estar en la raíz del dominio
│   └── {prefijo_activos}/                       # (Variante copia) Copia de static/ del empaquetado (NUNCA en git)
│
├── src/
│   ├── __init__.py                              # (0 bytes obligatorio)
│   ├── domain/                                  # CÍRCULO 1: Reglas de Negocio del Negocio (DDD Puro)
│   │   ├── compartido/                          # Conceptos de dominio usados por varios contextos
│   │   └── {bounded_context_tematico}/          # Bounded Context temático (Grita el dominio)
│   │       ├── __init__.py                      # (0 bytes obligatorio)
│   │       ├── entities.py                      # Entidades de negocio con identidad ({Entidad_1}, {Entidad_2})
│   │       ├── value_objects.py                 # Value Objects inmutables ({VO_1}, {VO_2})
│   │       ├── services.py                      # Servicios de Dominio / Lógica multi-entidad ({ServicioDominio_1})
│   │       ├── ports.py                         # Todas las interfaces hacia el exterior (*Port canónico; *Repository/*Gateway por compatibilidad)
│   │       ├── events.py                        # Eventos de Dominio ({EventoDominio_1})
│   │       └── exceptions.py                    # Excepciones de negocio de dominio puro
│   │
│   ├── application/                             # CÍRCULO 2: Reglas de la Aplicación (Casos de Uso / Interactors)
│   │   └── {bounded_context_tematico}/
│   │       ├── __init__.py                      # (0 bytes obligatorio)
│   │       ├── use_cases/                       # Orquestación de Casos de Uso (Verbos que gritan la acción)
│   │       │   ├── {nombre_caso_uso_1_verbo}.py # {NombreCasoUso1}Request, {NombreCasoUso1}Response y {NombreCasoUso1}UseCase(execute)
│   │       │   └── {nombre_caso_uso_2_verbo}.py # {NombreCasoUso2}Request, {NombreCasoUso2}Response y {NombreCasoUso2}UseCase(execute)
│   │       ├── dtos.py                          # (Cuando aplique) DTOs compartidos por 2 o más casos de uso
│   │       └── mappers.py                       # (Cuando aplique) Traductores puros DTO <-> Entity compartidos
│   │
│   ├── adapters/                                # CÍRCULO 3: Interface Adapters (Agnósticos de Frameworks Web)
│   │   └── {bounded_context_tematico}/
│   │       ├── __init__.py                      # (0 bytes obligatorio)
│   │       ├── controllers/                     # (Cuando aplique) Traducen una entrada externa a Request y llaman al UseCase
│   │       │   └── {nombre_controlador}.py      # class {NombreEntidad}Controller
│   │       ├── presenters/                      # (Cuando aplique) Traducen Response o excepciones a un formato de salida
│   │       │   └── {nombre_presentador}.py      # class {NombreEntidad}Presenter
│   │       └── gateways/                        # Implementan puertos sin base de datos (APIs, correo, archivos, reloj)
│   │           └── {tecnologia}_{servicio}.py   # class {Tecnologia}{Servicio}Port (implementa domain/.../ports.py)
│   │       └── migraciones_sql/                 # (Cuando aplique) Scripts SQL versionados (*.sql) aplicados al arranque/migración
│   │
│   ├── infrastructure/                          # CÍRCULO 4: Frameworks & Drivers (Detalles Externos; perfiles fastapi / cli / worker)
│   │   ├── fastapi/                             # (Cuando aplique — perfil HTTP) Mecanismo de entrega Web
│   │   │   ├── routers/                         # Endpoints REST delgados (Thin Controllers)
│   │   │   └── dependencies.py                  # Inyección de dependencias (Depends)
│   │   ├── composicion/                         # (Cuando aplique) Arma los casos de uso, sin importar FastAPI
│   │   │   ├── __init__.py                      # (0 bytes obligatorio)
│   │   │   └── {bounded_context_tematico}.py    # def crear_{nombre_caso_uso}(...) -> {NombreCasoUso}UseCase
│   │   ├── cli/                                 # (Cuando aplique — perfil CLI) Puntos de entrada por línea de comandos (argparse, sys.argv)
│   │   │   ├── __init__.py                      # (0 bytes obligatorio)
│   │   │   ├── {nombre_cli}.py                  # def main(argv: list[str] | None = None) -> int; delega en controllers/ o use_cases/
│   │   │   └── generar_sitio.py                 # Renderiza PAGINAS a public/; con --verificar sale con 1 si alguna difiere
│   │   ├── plantillas/                          # (Cuando aplique) Único paquete que importa jinja2
│   │   │   ├── __init__.py                      # (0 bytes obligatorio)
│   │   │   ├── entorno.py                       # crear_entorno() -> Environment (único) y renderizar(plantilla, contexto) -> str
│   │   │   └── sitio.py                         # Pagina(plantilla, salida, datos), PAGINAS y ARCHIVOS_A_MANO
│   │   ├── {orm_driver_dir}/                    # Persistencia concreta (ej. sqlalchemy, sqlite/, mysql/, postgres/)
│   │   │   ├── models/                          # DeclarativeBase y esquemas de tablas
│   │   │   └── repositories/                    # Implementaciones concretas de los puertos de persistencia de domain/.../ports.py
│   │   ├── {tech}/                              # Drivers o adaptadores técnicos por perfil/worker (ej. mqtt/, subprocess_runner/, {broker_driver_dir}/)
│   │   └── settings/                            # Configuración y Logging Centralizado
│   │       ├── __init__.py                      # (0 bytes obligatorio)
│   │       ├── config.py                        # Settings(BaseSettings) con pydantic-settings
│   │       └── logger.py                        # Logging estructurado JSON/texto configurado desde Settings
│   │
│   └── main.py                                  # Entrypoint ASGI (app = create_app())
│
└── tests/
    ├── __init__.py                              # (0 bytes obligatorio)
    ├── test_architecture.py                     # Validador AST del Guantelete de Restricciones
    ├── excepciones.py                           # (Cuando aplique) Excepciones declaradas, una por regla (regla 9)
    ├── unit/                                    # Pruebas unitarias de domain y use_cases
    ├── integration/                             # Pruebas de integración con DB/broker
    ├── e2e/                                     # Pruebas de endpoints FastAPI (httpx.AsyncClient)
    ├── docs/                                    # test_documentacion.py: links, rutas, índice, nombres y tamaño
    ├── scripts/                                 # pytest ejecuta scripts/ con subprocess; test_convenciones.py
    ├── deploy/                                  # pytest ejecuta y revisa deploy/
    └── frontend/                                # Pruebas del sitio estático (sincronía, archivos declarados, URLs de activos)
        └── js/                                  # {modulo}.test.mjs: node --test sobre cada dominio.js
```

#### Requerido o cuando aplique

El árbol indica **dónde va cada cosa**, no qué debe existir. Lo **requerido** está en todo proyecto. Lo demás se crea solo cuando se cumple su criterio: no se crean archivos ni carpetas vacíos para completar el árbol.

**Carpetas vacías:**
* **Sin `.gitkeep`:** no se versionan `.gitkeep`, `.keep` ni ningún archivo cuyo único fin sea conservar una carpeta vacía.
* **Un paquete con solo `__init__.py` cuenta como carpeta vacía:** se crea junto con su primer módulo.
* **Las carpetas de ejecución** (datos, logs, respaldos, informes, `tmp/`) van en `.gitignore`. Las crea quien escribe en ellas: el código con `mkdir(parents=True, exist_ok=True)` y los permisos que correspondan, o el script con `mkdir -p`.
* **Excepción de la plantilla:** `backend/template/`, la plantilla de código de este spec, conserva `src/domain/`, `src/application/`, `src/adapters/`, `tests/integration/` y `tests/e2e/` con solo su `__init__.py`, para mostrar el esqueleto de capas. Están declaradas en su `tests/excepciones.py` con la regla `test_sin_carpetas_vacias`. Un proyecto creado a partir de ella no tiene que hacer nada: cuando una de esas carpetas recibe su primer módulo, la excepción caduca (regla 9) y el test pide borrarla. Una carpeta que el proyecto no use, la borra.
* Lo verifica `test_sin_carpetas_vacias`, en `tests/test_architecture.py`: no hay `.gitkeep` ni `.keep` en `git ls-files`, y ningún paquete tiene solo `__init__.py`, salvo las excepciones declaradas.

**Requerido:**
* `.env.example`, `.gitignore` (incluyendo `.vscode/*` y `!.vscode/settings.json`), `pyrightconfig.json` y `.vscode/settings.json` (ver §5.6).
* `README.md` y `AGENTS.md` (alineados con `template/`).
* `src/main.py` (o entrypoint CLI/worker según el perfil del proyecto) y `src/infrastructure/settings/config.py`.
* `tests/test_architecture.py`.
* Un `__init__.py` de 0 bytes en `src/`, en `tests/` y en cada paquete que exista.

**Cuando aplique:**

| Archivo o carpeta | Se crea si |
| :--- | :--- |
| `.env` | Hay valores locales o secretos que configurar (nunca en git). |
| `domain/{ctx}/`, `application/{ctx}/`, `adapters/{ctx}/` | El contexto tiene código en esa capa. |
| `entities.py`, `value_objects.py`, `services.py`, `events.py`, `exceptions.py` | El dominio tiene al menos un elemento de ese tipo. |
| `ports.py` | El contexto necesita algo del exterior (persistencia, servicios externos, reloj). |
| `domain/compartido/` | Dos o más contextos usan el mismo concepto de dominio. |
| `use_cases/` | Hay al menos un caso de uso. |
| `controllers/`, `presenters/`, `gateways/` | Se cumple su condición (ver "Funcionamiento del círculo 3"). |
| `dtos.py`, `mappers.py` | Se cumple su condición de crecimiento (ver "Crecimiento de `application/`"). |
| `infrastructure/fastapi/` y `routers/` | El sistema expone HTTP (perfil `fastapi`). |
| `dependencies.py` | Los routers necesitan inyección de dependencias. |
| `infrastructure/composicion/` | 2 o más entradas (HTTP, CLI, MQTT, tareas) arman casos de uso (ver "Composición"). |
| `infrastructure/cli/` | Hay puntos de entrada por línea de comandos (perfil `cli`) o tareas operativas/programadas. |
| `infrastructure/{tech}/` | El perfil (`worker`, `cli`, `fastapi`) usa drivers o adaptadores técnicos dedicados (`mqtt/`, `subprocess_runner/`, etc.). |
| `{orm_driver_dir}/` | Hay persistencia (`sqlalchemy/`, `sqlite/`, `mysql/`, `postgres/`). |
| `adapters/{ctx}/migraciones_sql/` | Hay migraciones SQL explícitas (`*.sql`) versionadas por contexto. |
| `{broker_driver_dir}/` | Hay mensajería. |
| `settings/logger.py` | El sistema emite logs propios. |
| `unit/`, `integration/`, `e2e/` | Hay pruebas de ese nivel. |
| `data/`, `scripts/`, `modelos/`, `samples/` | El proyecto usa ese tipo de archivos. |
| `templates/`, `infrastructure/plantillas/entorno.py` | El backend arma HTML o texto: un sitio estático, correos o informes (ver "Plantillas con Jinja2"). |
| `templates/sitio/`, `static/`, `public/`, `plantillas/sitio.py`, `cli/generar_sitio.py`, `tests/frontend/` | El sistema publica páginas web estáticas. |
| `templates/{tipo_de_salida}/` | Un gateway arma correos o informes en ejecución. |
| `templates/correos/_tokens.j2` | Hay correos HTML (ver "Estilos CSS"). |
| `static/css/{componente}.css`, `static/css/{pagina}.css` | Se cumple su condición (ver "Estilos CSS"). |
| `static/js/`, `scripts/node/`, `tests/frontend/js/` | El sitio tiene comportamiento en el navegador (ver "JavaScript del sitio"). |
| `dominio.js`, `vista.js`, `static/js/compartido/` | Se cumple su condición (ver "JavaScript del sitio"). |
| `scripts/lib/`, `deploy/`, `run.sh`, `.githooks/`, `tests/scripts/`, `tests/deploy/` | El proyecto tiene ese tipo de scripts (ver "Scripts de shell"). |
| `docs/` y sus carpetas, `tests/docs/`, `CLAUDE.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md` | Se cumple su condición (ver "Documentación"). |
| `sections/`, `components/`, `data/sitio/`, `public/{prefijo_activos}/` | Se cumple su condición (ver "Plantillas con Jinja2"). |

---

### 4.3. Especificación de Configuración & Logging Centralizado

#### A. Gestión de Entorno (`.env`, `.env.example`, `.gitignore`)
* **Regla de Seguridad:** El archivo `.env` contiene credenciales sensibles y **NUNCA** se commitea a Git. El archivo `.gitignore` debe excluir explícitamente `.env` y `.env.*` (excepto `!.env.example`), `tmp/` y las carpetas que el sistema crea al ejecutarse (datos, logs, respaldos, informes). Si el sitio estático usa la variante copia, también excluye `public/{prefijo_activos}/`.
* **Plantilla Canónica (`.env.example`):** Define todas las claves de configuración necesarias con valores ficticios o de desarrollo para guiar el setup local y pipelines de CI/CD.

#### B. `src/infrastructure/settings/config.py` (Pydantic Settings)
* Centraliza toda la configuración del sistema en una clase `Settings` derivada de `pydantic_settings.BaseSettings`:
  ```python
  from functools import lru_cache
  from typing import List
  from pydantic import Field, model_validator
  from pydantic_settings import BaseSettings, SettingsConfigDict

  ENTORNOS_LOCALES = frozenset({"development", "test"})
  CLAVES_OBLIGATORIAS = ("SECRET_KEY",)
  MARCA_DE_EJEMPLO = "change-this"

  class Settings(BaseSettings):
      model_config = SettingsConfigDict(
          env_file=".env",
          env_file_encoding="utf-8",
          case_sensitive=True,
          extra="ignore",
          hide_input_in_errors=True,  # el error de arranque no muestra secretos
      )

      # Entorno
      ENVIRONMENT: str = Field(default="production")
      DEBUG: bool = Field(default=False)
      LOG_LEVEL: str = Field(default="INFO")

      # API
      PROJECT_NAME: str = Field(default="{nombre_del_sistema_o_proyecto}")
      VERSION: str = Field(default="1.0.0")
      API_V1_PREFIX: str = Field(default="/api/v1")
      ALLOWED_HOSTS: List[str] = Field(default_factory=lambda: ["*"])

      # Seguridad
      SECRET_KEY: str = Field(default="")
      ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60)

      # Base de Datos
      DATABASE_URL: str = Field(default="sqlite+aiosqlite:///./app.db")

      @model_validator(mode="after")
      def exigir_claves_reales(self) -> "Settings":
          if self.ENVIRONMENT in ENTORNOS_LOCALES:
              return self
          invalidas = [
              nombre
              for nombre in CLAVES_OBLIGATORIAS
              if not str(getattr(self, nombre)).strip()
              or MARCA_DE_EJEMPLO in str(getattr(self, nombre))
          ]
          if invalidas:
              raise ValueError(f"Falta un valor real para {', '.join(invalidas)}")
          return self

  @lru_cache()
  def get_settings() -> Settings:
      return Settings()
  ```
* **En producción no se arranca con una configuración insegura:** si falta una clave de `CLAVES_OBLIGATORIAS`, o conserva el valor de `.env.example`, `Settings()` falla y el proceso no inicia.
  * El control solo se omite con `ENVIRONMENT` igual a `development` o `test`. Sin `ENVIRONMENT`, o con un valor desconocido, se asume producción.
  * Los valores de ejemplo de `.env.example` contienen `change-this`: así se reconocen.
  * El proyecto agrega a `CLAVES_OBLIGATORIAS` toda clave sin la cual una protección quedaría apagada en silencio (ej. la del antibots).

#### C. `src/infrastructure/settings/logger.py` (Logging Estructurado)
* Centraliza la inicialización de loggers con formato estructurado (JSON en producción, formateado en desarrollo):
  ```python
  import logging
  import sys
  from src.infrastructure.settings.config import get_settings

  def setup_logging() -> logging.Logger:
      settings = get_settings()
      log_level = getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO)
      
      logging.basicConfig(
          level=log_level,
          format="%(asctime)s | %(levelname)-8s | %(name)s:%(funcName)s:%(lineno)d - %(message)s",
          handlers=[logging.StreamHandler(sys.stdout)],
      )
      logger = logging.getLogger(settings.PROJECT_NAME)
      logger.setLevel(log_level)
      return logger

  logger = setup_logging()
  ```

---

#### Puertos del Dominio: un solo `ports.py`

Todo lo que el contexto necesita del exterior se declara en `domain/{bounded_context}/ports.py`. El sufijo canónico de la clase es `*Port` (alineado con `datamaq-telemetry` y `power-analyzer-reversing`); `*Repository` y `*Gateway` siguen aceptados por compatibilidad con proyectos existentes. La implementación concreta vive en `adapters/` o `infrastructure/`.

| Necesidad | Nombre canónico (y compatibilidad) | Se implementa en |
| :--- | :--- | :--- |
| Persistencia | `{Entidad}Port` (compat.: `{Entidad}Repository`) | `infrastructure/{driver}/repositories/` |
| Servicios externos y capacidades técnicas intercambiables (correo, APIs, chat, antibots, reloj, ids, `data/`, o motores puros de NLP/DSP/IR/ML que no sean *Core Domain*) | `{Servicio}Port` (compat.: `{Servicio}Gateway`) | `adapters/{ctx}/gateways/`, como `{Tecnologia}{Servicio}Port` o `{Tecnologia}{Servicio}Gateway` (ej. `SmtpCorreoPort`, `HmmVozGateway`) |

* También van aquí los puertos que usa un solo caso de uso: no se declaran puertos en `application/`.
* Los puertos usan tipos del dominio, nunca DTOs, porque `domain` no importa de `application`.
* `ports.py` **solo** declara interfaces (`Protocol` o `ABC`): nunca define `@dataclass`, Value Objects ni entidades auxiliares (que van en `value_objects.py` o `entities.py`), y cada interfaz respeta el sufijo canónico `*Port` (o `*Repository` / `*Gateway` por compatibilidad).

---

#### Crecimiento de `application/`: del MVP al proyecto maduro

Cada pieza empieza en su forma mínima y crece por separado, cuando se cumple su condición. No hay un "modo MVP" o "modo maduro" para todo el proyecto.

| Pieza | Forma inicial | Condición | Forma madura |
| :--- | :--- | :--- | :--- |
| Request y Response | En el archivo de su caso de uso | El archivo supera las 400 líneas | `dtos/{nombre_caso_uso}.py` |
| DTO compartido | No existe | Lo usan 2 o más casos de uso | `dtos.py`, o `dtos/compartidos.py` si ya existe `dtos/` |
| Mapper | Función privada en el caso de uso | La usan 2 o más casos de uso | `mappers.py` |
| `mappers.py` | Un archivo | Supera las 400 líneas | `mappers/{tema}.py` |
| `use_cases/` | Carpeta plana | Más de 15 casos de uso | Dividir el contexto o, si es uno solo, subcarpetas por tema |

* **No se adelanta:** sin condición cumplida, la pieza no se crea.
* **No se posterga:** al cumplirse la condición, se divide en un commit propio, sin mezclarlo con una feature.
* **La condición se mide:** líneas, usos o cantidad de archivos, nunca por criterio personal.
* **Un caso de uso nunca importa de otro caso de uso:** lo compartido pasa a `dtos.py` o `mappers.py`.
* **`dtos.py` y `dtos/` no conviven:** al crear la carpeta, `dtos.py` pasa a ser `dtos/compartidos.py`.
* Un mapper existe solo si transforma algo. Si sería una copia directa, no se crea.

---

#### División de archivo a carpeta (más de 400 líneas)

Cuando un archivo supera las 400 líneas, se convierte en una carpeta del mismo nombre (`services.py` → `services/`), con un `__init__.py` de 0 bytes y archivos por tema con nombres descriptivos, sin subcarpetas.

* **Cómo se cuenta:** con el criterio de `tests/test_god_components.py` (`count_lines`): no cuentan las líneas vacías ni las que empiezan con `#`; los docstrings sí cuentan.
* **Aplica a:** los archivos de `domain/{bounded_context}/` (`entities`, `value_objects`, `services`, `ports`, `events`, `exceptions`), a `dtos.py` y `mappers.py` de `application/{bounded_context}/`, y a `infrastructure/fastapi/dependencies.py` (→ `dependencies/`, un archivo por contexto).
* **No aplica a:** `use_cases/`, que crece según la tabla anterior, ni a `adapters/`, que ya son carpetas con un concepto por archivo.
* **Qué va en `services/` y cuándo dividir el contexto:** la ausencia de I/O es condición necesaria pero no suficiente para ubicar código en `domain/{bounded_context}/services/`. Solo van reglas de negocio expresadas en lenguaje ubicuo (sin I/O ni librerías científicas/ML pesadas); los algoritmos técnicos intercambiables van detrás de un puerto (`ports.py`) en `adapters/{ctx}/gateways/`. Si `services/` supera los 10 archivos o mezcla subdominios técnicos distintos (ej. `voz`, `busqueda`), se divide en otro bounded context.

---

#### Funcionamiento del círculo 3 (`adapters/`)

El círculo 3 hace una sola cosa: traducir entre el formato del mundo externo y el de los casos de uso. No decide reglas de negocio ni conoce FastAPI o la base de datos.

```
Entrada:  router (4) → controller (3) → caso de uso (2)
Exterior: caso de uso (2) → puerto (1) ← gateway (3) → servicio externo
Salida:   caso de uso (2) → Response → presenter (3) → router (4)
```

Si no hace falta un controller, el router o la CLI llama directo al caso de uso.

| | Controller | Gateway | Presenter |
| :--- | :--- | :--- | :--- |
| **Traduce** | Entrada externa → `Request` | Dominio ↔ servicio externo | `Response` o excepción → formato de salida |
| **Llama a** | Un caso de uso | Un servicio externo | Nadie: es puro |
| **Errores** | Rechaza entradas mal formadas | Convierte errores técnicos en excepciones del dominio | Arma el mensaje visible |
| **No debe** | Tener reglas de negocio | Devolver JSON crudo o tipos de la librería | Hacer I/O ni calcular reglas |

**Cuándo se crea cada pieza:**

| Pieza | Se crea si | Mientras tanto |
| :--- | :--- | :--- |
| `gateways/{tecnologia}_{servicio}.py` | Hay un puerto que implementar sin base de datos | No existe |
| `controllers/{tema}.py` | La entrada no llega con la forma del `Request` (webhook, mensaje MQTT), o 2 o más entradas repiten la misma traducción | El router o la CLI llama al caso de uso |
| `presenters/{tema}.py` | 2 o más entradas usan el mismo formato de salida | Función privada en el router, o se entrega el `Response` tal cual |

No hay carpeta `view_models/`: el modelo de salida va en el archivo de su presenter.

**Dónde se implementa un puerto:** si la implementación importa un ORM o un driver de base de datos, va en `infrastructure/{driver}/repositories/`. Cualquier otra va en `adapters/{bounded_context}/gateways/`.

**Reglas:**
* **La configuración entra por el constructor:** `adapters` no importa `Settings`. `infrastructure` crea el gateway y le pasa la URL, la clave o el cliente.
* **Nada externo cruza hacia adentro:** ni respuestas de la librería, ni diccionarios crudos, ni sus excepciones.
* **Los códigos HTTP quedan en el círculo 4:** el presenter arma el mensaje; el router elige el código (404, 409).
* **Un adaptador no llama a otro:** quien coordina es el caso de uso.

**Ejemplo de gateway:**

```python
"""src/adapters/ventas/gateways/http_cotizacion.py — Cotización del dólar por HTTP."""

from decimal import Decimal

import httpx

from src.domain.ventas.exceptions import CotizacionNoDisponible
from src.domain.ventas.ports import CotizacionGateway
from src.domain.ventas.value_objects import Cotizacion


class HttpCotizacionGateway(CotizacionGateway):
    def __init__(self, cliente: httpx.Client, url: str) -> None:
        self._cliente = cliente
        self._url = url

    def obtener_dolar(self) -> Cotizacion:
        try:
            respuesta = self._cliente.get(self._url)
            respuesta.raise_for_status()
            return Cotizacion(valor=Decimal(str(respuesta.json()["venta"])))
        except (httpx.HTTPError, KeyError, TypeError, ValueError, ArithmeticError) as error:
            raise CotizacionNoDisponible() from error
```

---

#### Composición: quién crea y conecta los objetos

Componer es crear los repositorios y gateways, pasarles su configuración y dárselos al caso de uso. Siempre ocurre en `infrastructure/`.

| Etapa | Condición | Dónde se arma |
| :--- | :--- | :--- |
| Inicial | Una sola entrada, por HTTP | `fastapi/dependencies.py` |
| Madura | 2 o más entradas (HTTP, CLI, MQTT, tareas) arman casos de uso | `composicion/{bounded_context}.py` |

* **`composicion/` no importa FastAPI:** en la etapa madura, `dependencies.py` solo envuelve sus funciones con `Depends`. Los routers no cambian.
* **Un solo armado por caso de uso:** ninguna entrada repite el armado por su cuenta.
* **`composicion/` no decide cuánto viven los recursos:** cada entrada abre y cierra su sesión de base de datos (por request en HTTP, por ejecución en la CLI, por mensaje en MQTT) y la pasa como argumento.

```python
# src/infrastructure/composicion/ventas.py
def crear_registrar_venta(sesion: Session) -> RegistrarVentaUseCase:
    return RegistrarVentaUseCase(SqlAlchemyVentaRepository(sesion))


# src/infrastructure/fastapi/dependencies.py
def get_registrar_venta(sesion: Session = Depends(get_sesion)) -> RegistrarVentaUseCase:
    return crear_registrar_venta(sesion)
```

---

#### Plantillas con Jinja2

Jinja2 arma todo el HTML o texto que produce el backend. Soporta modo **`ssg`** (por defecto en `[tool.architecture] jinja2_mode = "ssg"` de `pyproject.toml`) y modo **`ssr`** (`jinja2_mode = "ssr"`):

| Uso | Cuándo se renderiza | Quién la renderiza | Plantillas | Resultado |
| :--- | :--- | :--- | :--- | :--- |
| Sitio estático (`ssg`) | Antes del despliegue | `cli/generar_sitio.py` | `templates/sitio/` | `public/{pagina}.html`, en git |
| Salidas en ejecución (correos, informes) | Cuando lo pide un caso de uso | Un gateway de `adapters/` | `templates/{tipo_de_salida}/` | Un `str` que el gateway envía o guarda |
| Respuestas HTTP dinámicas (`ssr`, opt-in) | En cada request (solo con `jinja2_mode = "ssr"`) | `infrastructure/fastapi/` o `infrastructure/plantillas/` | `templates/` | `TemplateResponse` con `StrictUndefined` |

Un proyecto puede tener uno de estos usos, varios o ninguno. En proyectos API/SSG (`jinja2_mode = "ssg"`), FastAPI no renderiza plantillas en cada request.

**Entorno único (`infrastructure/plantillas/entorno.py`):**
* `crear_entorno()` es el único `jinja2.Environment` del proyecto y fija las opciones de todas las plantillas:
  * `loader`: `FileSystemLoader` sobre `templates/`.
  * `autoescape`: `select_autoescape(["html", "html.j2"])`. Escapa el HTML; las plantillas `.txt.j2` quedan sin escapar.
  * `undefined`: `jinja2.StrictUndefined`. Una variable faltante hace fallar el render en vez de dejar un hueco. Un dato opcional se pasa siempre, con valor `None`, y la plantilla lo resuelve con `{% if %}`. Vale también para los argumentos de las macros.
  * `trim_blocks` y `lstrip_blocks` activos.
* `renderizar(plantilla: str, contexto: Mapping[str, object]) -> str` es la única forma de renderizar.
* **Solo `infrastructure/plantillas/` importa `jinja2`.** Quien necesita renderizar recibe `renderizar` por su constructor; `infrastructure` lo conecta al componer.

**Las plantillas no calculan:**
* Solo muestran valores, recorren listas y eligen variantes con `{% if %}`. Los cálculos, los formatos de precios y las reglas se resuelven en Python antes del render.
* **Un dato vive en un solo lugar** (regla 4): las plantillas no escriben a mano valores del negocio (medidas, materiales, mínimos), sino que los reciben del contexto.

##### Sitio estático

```
templates/sitio/pages/{pagina}.html.j2 ─┐
data/sitio/{pagina}.yaml ───────────────┼─→ cli/generar_sitio.py ─→ public/{pagina}.html
data/{tema}.yaml (catálogo, parámetros) ┘
static/ ──────────────────────────────────→ servidor web en /{prefijo_activos}/
datos que cambian sin despliegue ─────────→ API en ejecución (nunca en el HTML estático)
```

**Qué va en cada lugar:**

| Lugar | Contiene | Lo escribe | En git |
| :--- | :--- | :--- | :--- |
| `templates/sitio/` | Plantillas de las páginas | A mano | Sí |
| `data/{tema}.yaml` | Catálogos y parámetros del negocio (los mismos que usa el backend) | A mano | Sí |
| `data/sitio/` | Textos editoriales de cada página | A mano | Sí |
| `static/` | CSS, JS, fuentes, imágenes y documentos descargables | A mano | Sí |
| `public/{pagina}.html` | El HTML de cada página de `PAGINAS` | El generador | Sí, verificado en CI |
| `public/{archivo_raiz}` | Lo que debe estar en la raíz del dominio (ej. `404.html`, `robots.txt`, `favicon.ico`, `site.webmanifest`, la configuración de `{servidor_web}`) | A mano | Sí |
| `public/{prefijo_activos}/` | Copia de `static/` (solo en la variante copia) | El empaquetado | No (en `.gitignore`) |

**Plantillas:**
* `base.html.j2` define el esqueleto. Cada plantilla de `pages/` lo extiende con `{% extends %}`.
* `sections/` se crea cuando la plantilla de una página supera las 400 líneas: cada parte pasa a `sections/{seccion}.html.j2` y la página la incluye con `{% include %}`.
* `components/` se crea cuando un fragmento se repite en 2 o más secciones o páginas: pasa a ser una macro.
* `data/sitio/` se crea cuando una página necesita textos editoriales (títulos, descripciones, preguntas frecuentes). Un YAML por página. Los valores del negocio no van acá: van en `data/{tema}.yaml`.
* Las URLs de los activos empiezan con `/{prefijo_activos}/` (ej. `/assets/`), nunca con `/static/`: el nombre de la carpeta no se publica.

**Generador (`plantillas/sitio.py` y `cli/generar_sitio.py`):**
* **Una página es una entrada en `PAGINAS`**, con su plantilla, su archivo de salida y sus datos. Agregar una página no requiere un script nuevo.
* **Los valores del negocio se cargan con el mismo gateway que usa el backend** (ej. `YamlCatalogoGateway`): el esquema se valida en un solo lugar y el generador falla si `data/` no lo cumple.
* **El JS no tiene valores del negocio escritos a mano.** Los que necesita (opciones, mínimos, máximos) el generador los vuelca en el bloque `<script type="application/json" id="config">` de la página, y el JS los lee de ahí (ver "JavaScript del sitio").
* `ARCHIVOS_A_MANO` lista los archivos de `public/` que no genera nadie.
* **Cada HTML generado se marca:** `base.html.j2` emite, en la línea siguiente a `<!DOCTYPE html>`, el comentario `<!-- GENERADO desde templates/{{ plantilla_origen }}: no editar -->`. El generador pasa `plantilla_origen`.
* **`--verificar`** no escribe nada: sale con 1 si alguna página difiere de su render. Corre en CI.
* **Lo que depende del despliegue lo pone el despliegue (cuando aplique).** Si las URLs llevan versión de caché o la CSP lleva hashes, el HTML de git tiene un marcador (ej. `?v=__VERSION__`) y el despliegue lo reemplaza. Así el HTML no cambia con cada commit.

**Cómo se sirven los activos:** se elige una variante y se documenta.

| Variante | Producción | Empaquetado |
| :--- | :--- | :--- |
| Alias | `{servidor_web}` sirve `public/` y publica `static/` en `/{prefijo_activos}/` | No copia nada |
| Copia | `{servidor_web}` sirve solo `public/` | Copia `static/` a `public/{prefijo_activos}/` y falla si la copia no existe |

* **Desarrollo:** FastAPI monta `/{prefijo_activos}` → `static/` y `/` → `public/` con `StaticFiles`, solo si `Settings` lo habilita. Es la única relación de FastAPI con el sitio.

**Pruebas (`tests/frontend/`):**
* Cada entrada de `PAGINAS` coincide con su render.
* Cada archivo de `public/` (salvo `{prefijo_activos}/`) está en `PAGINAS` o en `ARCHIVOS_A_MANO`.
* Cada URL `/{prefijo_activos}/...` de las páginas existe en `static/`.
* Ningún texto de los catálogos de `data/` aparece escrito literalmente en `templates/` ni en `static/` (los números no se controlan: darían falsos positivos).

##### Salidas en ejecución (correos, informes)

* El caso de uso pide la salida a través de un puerto del dominio (ej. `CorreoGateway`). No sabe que existe una plantilla.
* El gateway recibe `renderizar` por su constructor, arma el contexto con los datos que le pasa el caso de uso y renderiza `{tipo_de_salida}/{nombre}.{html|txt}.j2`. No importa `jinja2`.
* **Un documento HTML completo sale siempre de una plantilla:** el escape lo hace el entorno. Los fragmentos cortos que no son documentos (ej. una línea con `<b>` para Telegram) pueden armarse en Python, escapando cada valor con `html.escape`.
* Cada plantilla tiene una prueba que la renderiza con un contexto de ejemplo. Con `StrictUndefined`, una variable faltante hace fallar esa prueba.

```python
"""src/adapters/cuentas/gateways/smtp_correo.py — Correos de la cuenta por SMTP."""

from collections.abc import Callable, Mapping
from email.message import EmailMessage
import smtplib

from src.domain.cuentas.exceptions import CorreoNoEnviado
from src.domain.cuentas.ports import CorreoGateway
from src.domain.cuentas.value_objects import Email

Renderizar = Callable[[str, Mapping[str, object]], str]


class SmtpCorreoGateway(CorreoGateway):
    def __init__(self, cliente: smtplib.SMTP, remitente: str, renderizar: Renderizar) -> None:
        self._cliente = cliente
        self._remitente = remitente
        self._renderizar = renderizar

    def enviar_restablecimiento(self, destino: Email, enlace: str) -> None:
        mensaje = EmailMessage()
        mensaje["From"] = self._remitente
        mensaje["To"] = destino.valor
        mensaje["Subject"] = "Restablecé tu contraseña"
        contexto = {"enlace": enlace}
        mensaje.set_content(self._renderizar("correos/restablecimiento.txt.j2", contexto))
        mensaje.add_alternative(
            self._renderizar("correos/restablecimiento.html.j2", contexto), subtype="html"
        )
        try:
            self._cliente.send_message(mensaje)
        except (smtplib.SMTPException, OSError) as error:
            raise CorreoNoEnviado() from error
```

```python
# src/infrastructure/composicion/cuentas.py
from src.infrastructure.plantillas.entorno import renderizar

def crear_restablecer_contrasena(sesion: Session, smtp: smtplib.SMTP) -> RestablecerContrasenaUseCase:
    correo = SmtpCorreoGateway(smtp, get_settings().SMTP_REMITENTE, renderizar)
    return RestablecerContrasenaUseCase(SqlAlchemyCuentaRepository(sesion), correo)
```


---

#### Estilos CSS

El CSS es opcional y tiene dos casos. Un proyecto sin sitio ni correos HTML no tiene CSS.

| Caso | Se crea si | Dónde van los estilos | Cómo llegan al HTML |
| :--- | :--- | :--- | :--- |
| Sitio | El sistema publica páginas web estáticas | `static/css/` | `<link>` desde `templates/sitio/base.html.j2` |
| Correos HTML | Un gateway envía correos HTML | Atributos `style=` en `templates/correos/`, con valores de `_tokens.j2` | Inline en cada elemento |

##### CSS del sitio

* **CSS plano:** sin Sass, PostCSS, Tailwind ni paso de build. Se usan variables CSS nativas (`var(--nombre)`).
* **Hojas:**

  | Archivo | Contiene | Se crea si |
  | :--- | :--- | :--- |
  | `tokens.css` | Solo variables en `:root` (colores, tipografía, espacios, radios, sombras), el modo oscuro y `@font-face` | Hay CSS del sitio |
  | `{componente}.css` | Un componente (ej. `asistente.css`) | El componente se usa en 2 o más páginas |
  | `{pagina}.css` | Los estilos de una página (ej. `inicio.css`, `legales.css`) | La página tiene estilos propios |

* **Orden de carga:** `tokens.css`, después los componentes y por último la página. `base.html.j2` enlaza los dos primeros y cada página agrega el suyo en un bloque. Los `href` siguen la forma `/{prefijo_activos}/css/{archivo}.css`.
* **División:** una hoja de más de 400 líneas (sin contar vacías ni comentarios) se convierte en una carpeta del mismo nombre, con un archivo por sección (`inicio.css` → `inicio/{seccion}.css`).

**Reglas (todas medibles):**
1. **Colores solo en `tokens.css`:** fuera de ese archivo no hay valores hex, `rgb()`, `rgba()`, `hsl()` ni `hsla()`. Se permiten `transparent`, `currentColor` e `inherit`.
2. **Prefijo y BEM:** toda clase sigue la forma `{prefijo}-bloque__elemento--modificador` (ej. `mp-card__media--destacada`). Los estados usan `is-` (ej. `is-abierto`).
3. **`!important` solo dentro de `@media (prefers-reduced-motion: reduce)`.**
4. **Breakpoints declarados:** `tokens.css` los lista en un comentario `/* breakpoints: 1240px 1024px 768px 640px */`, y cada `@media` con ancho usa uno de esa lista. Van en un comentario porque las variables CSS no funcionan dentro de `@media`.
5. **Modo oscuro solo en `tokens.css` (cuando aplique):** `prefers-color-scheme` y `[data-theme]` solo redefinen tokens. Las demás hojas no tienen reglas de modo oscuro.
6. **Sin estilos inline:** ni atributo `style=` ni etiqueta `<style>` en `templates/sitio/` ni en `public/*.html`. Los valores de presentación (ej. la posición de una imagen) son modificadores BEM en la hoja, nunca campos de `data/`. Así la CSP queda en `style-src 'self'`, sin `'unsafe-inline'`.
7. **Las URLs dentro del CSS son relativas a la hoja** (ej. `url("../fonts/inter.woff2")`) y funcionan con cualquier `{prefijo_activos}`.

**Pruebas (`tests/frontend/test_css.py`, con pytest y sin dependencias nuevas):**
* Las reglas 1 a 6, con expresiones regulares sobre `static/css/`, `templates/sitio/` y `public/`.
* Llaves y comentarios balanceados en cada hoja.
* Cada hoja de `static/css/` está enlazada desde al menos una página: no hay hojas muertas.

##### CSS de correos HTML

* **Inline:** cada elemento lleva su `style=` en la plantilla. Sin `<style>` ni `<link>`, porque varios clientes de correo los ignoran. Es la única excepción a la regla 6.
* **Los valores salen de `templates/correos/_tokens.j2`:** se declaran con `{% set color_texto = "#0f172a" %}` y cada plantilla los importa con `{% import "correos/_tokens.j2" as t %}` para usarlos como `style="color: {{ t.color_texto }}"`. El guion bajo indica que el archivo no se renderiza solo.
* **Colores solo en `_tokens.j2`:** ninguna otra plantilla de `correos/` tiene valores hex, `rgb()` ni `hsl()`.
* **Si hay sitio y correos:** un token con el mismo nombre en los dos lugares (`--color-texto` en `tokens.css` y `color_texto` en `_tokens.j2`) tiene el mismo valor. Lo controla un test.

**Pruebas:** cada correo se renderiza con un contexto de ejemplo (ver "Salidas en ejecución"). El test verifica además que el HTML no tenga `<style>` ni `<link>` y que las plantillas de `correos/` no tengan colores fuera de `_tokens.j2`.


---

#### JavaScript del sitio

Es opcional: existe si el sitio tiene comportamiento en el navegador. Un proyecto sin sitio, o con un sitio que solo muestra contenido, no tiene JS.

Este spec es para un proyecto backend: el JS es el de las páginas que genera con Jinja2, sin framework ni build. Una aplicación frontend (Vue, Vite, TypeScript) es otro proyecto, con su propio repo, y se rige por [`srs-spec-frontend-vue-vite.md`](../frontend/srs-spec-frontend-vue-vite.md).

* **Módulos ES sin build:** el navegador carga los `.js` tal como están en git. No hay TypeScript, bundler ni minificación. Node se usa solo en desarrollo y en CI (eslint y `node --test`), nunca en producción.
* **Import map generado:** el generador escribe un `<script type="importmap">` con todos los módulos de `static/js/`, cada uno con `?v=__VERSION__`. El mapa sale de los archivos, nunca de una lista escrita a mano: un módulo que no está en el mapa se pide sin versión, y el navegador puede usar una copia vieja.

**Módulos (`static/js/{modulo}/`):**

| Archivo | Contiene | Se crea si | No debe |
| :--- | :--- | :--- | :--- |
| `arranque.js` | El punto de entrada: lee la configuración, crea la vista y conecta los eventos con el dominio | Siempre. Un módulo simple es solo este archivo | Tener reglas de negocio cuando existe `dominio.js` |
| `dominio.js` | Lógica pura: validaciones, cálculos y estados | El módulo tiene lógica que se puede probar sin navegador | Usar `document`, `window`, `globalThis`, `fetch` ni `localStorage` |
| `vista.js` | Lectura y cambios del DOM | Existe `dominio.js` | Tener reglas de negocio |

* Cada `<script type="module">` de las plantillas apunta a un `arranque.js`.
* **División:** un archivo de más de 400 líneas (sin contar vacías ni comentarios) se divide por tema dentro del mismo módulo (ej. `envio.js`, `validacion.js`).
* **Lo compartido:** un módulo no importa el `vista.js` ni el `arranque.js` de otro. Lo que usan 2 o más módulos va en `static/js/compartido/`.

**Configuración (un solo bloque JSON):**
* Cada página lleva un único `<script type="application/json" id="config">` con dos tipos de valores:
  * **Del negocio** (opciones, mínimos, máximos): los escribe el generador desde `data/` (regla 4).
  * **Del entorno** (claves públicas, IDs de medición): son marcadores `__NOMBRE__` que el despliegue reemplaza con los valores de su configuración.
* Solo los `arranque.js` leen la configuración (`JSON.parse(document.getElementById("config").textContent)`), y les pasan a `dominio.js` y `vista.js` únicamente lo que usan.
* **Un marcador sin reemplazar significa "sin valor":** el módulo desactiva esa función en vez de fallar (ej. sin la clave de verificación antibots, el formulario funciona sin ella).
* **Nunca secretos:** el bloque solo tiene valores públicos. Los secretos viven en el `Settings` del backend.
* **Sin variables globales propias:** ningún archivo asigna propiedades a `window` ni a `globalThis`.

**Scripts en el HTML:**
* Inline solo va lo que no se ejecuta: `application/json`, `application/ld+json` e `importmap`.
* Todo script ejecutable es un archivo de `static/js/`. Lo que debe correr antes de pintar la página (ej. aplicar el tema guardado) es un script clásico en el `<head>`, sin `defer` ni `type="module"`.
* No se usan atributos de eventos (`onclick=` y similares).
* Así la CSP queda en `script-src 'self'`, más el hash del import map que calcula el despliegue.

**Herramientas (`scripts/node/`):**
* `package.json` solo con `devDependencies` (`eslint`, `@eslint/js`, `globals`). `package-lock.json` va en git; `node_modules/` no va en git ni en el paquete.
* `eslint.config.mjs` aplica las reglas medibles:

  | Regla | Regla de eslint |
  | :--- | :--- |
  | Sin `console` (salvo el módulo de depuración, si existe, declarado como excepción) | `no-console` |
  | `dominio.js` sin `document`, `window`, `globalThis`, `fetch` ni `localStorage` | `no-restricted-globals` en `**/dominio.js` |
  | Sin asignaciones a `window.*` ni `globalThis.*` | `no-restricted-syntax` |
  | Archivos de hasta 400 líneas | `max-lines` con `skipBlankLines` y `skipComments` |

**Pruebas:**
* **`tests/frontend/js/{modulo}.test.mjs`:** `node --test` (el runner nativo, sin dependencias) prueba cada `dominio.js`. Si falta Node, el CI falla: no se saltea.
* **`tests/frontend/` con pytest:**
  * Ninguna plantilla ni página de `public/` tiene scripts inline ejecutables ni atributos de eventos.
  * Cada `<script type="module">` apunta a un `arranque.js` que existe.
  * El import map lista todos los módulos de `static/js/`.
  * Cada página tiene a lo sumo un bloque `id="config"`, con JSON válido.


---

#### Persistencia SQLite/Postgres/MySQL y Tareas Operativas

* **Repositorios por motor (`src/infrastructure/{sqlite,mysql,postgres}/`):** Las implementaciones concretas de los puertos de persistencia (`domain/{ctx}/ports.py`) viven en `src/infrastructure/{motor}/repositories/` (o `src/infrastructure/sqlalchemy/repositories/` cuando se abstrae con ORM).
* **Migraciones SQL (`src/adapters/{ctx}/migraciones_sql/*.sql`):** Cuando el proyecto gestiona DDL/migraciones en SQL puro por contexto, los scripts `.sql` se versionan en `src/adapters/{ctx}/migraciones_sql/` y se ejecutan de forma idempotente al arranque o mediante CLI.
* **SQLite en producción:** Cuando se opera SQLite en producción:
  * Activar modo **WAL** (`PRAGMA journal_mode=WAL;`), `PRAGMA synchronous=NORMAL;` y `PRAGMA busy_timeout=5000;`.
  * Proteger el arranque y las migraciones con un **lock de arranque** (ej. `fcntl.flock` o lockfile exclusivo) para evitar carreras entre workers.
  * Realizar **respaldos en caliente** usando la API de backup de SQLite (`sqlite3.Connection.backup` o `sqlite3 ... ".backup ..."`) hacia la carpeta de respaldos (ignorada en git); nunca copiar el archivo `.db` en caliente con `cp`.
* **Tareas programadas y operativas (`src/infrastructure/cli/`):** Toda tarea programada (cron, systemd timer, respaldos, purgas, migraciones) se implementa como módulo en `src/infrastructure/cli/` invocando casos de uso o controladores. Se evita crear carpetas puente paralelas como `operacion/` fuera del árbol canónico.

---

#### Scripts de shell

Son opcionales. Bash encadena comandos externos; la lógica va en Python.

**Qué va en shell y qué va en Python:**

| Va en un `.sh` | Va en una CLI de Python (`infrastructure/cli/`) |
| :--- | :--- |
| Encadenar comandos externos: `git`, `ssh`, `rsync`, `systemctl`, `docker`, `pytest`, `npm` | Procesar datos: leer o escribir JSON, YAML o CSV, calcular, validar o transformar texto |
| Copiar y mover archivos, y fijar sus permisos | Decidir según reglas del negocio |
| Reemplazar marcadores simples con `sed` (ej. `__VERSION__`) | Generar archivos con estructura (HTML, configuraciones) |

* El `.sh` invoca la CLI con `python -m src.infrastructure.cli.{nombre}`. Un `.sh` no tiene `python -c` ni heredocs que alimenten a Python.

**Ubicación:**

| Lugar | Contiene | Corre en |
| :--- | :--- | :--- |
| `scripts/` | Desarrollo, CI y operación desde la máquina local (ej. `ci.sh`, `empaquetar.sh`, `desplegar-produccion.sh`) | La máquina de desarrollo o el CI |
| `scripts/lib/` | Funciones compartidas | Se cargan con `source`, no se ejecutan |
| `deploy/` | Lo que se instala o corre en el servidor: `instalar.sh`, units de systemd, vhost, `sudoers` | El servidor |
| `run.sh` | El arranque local | La máquina de desarrollo |
| `.githooks/` | Hooks de git, sin extensión (se activan con `git config core.hooksPath .githooks`) | La máquina de desarrollo |

* No hay scripts fuera de esos lugares: ni en `tmp/`, ni en `data/`, ni en `tests/` (las pruebas son de pytest).
* La configuración de `deploy/` va en git solo como ejemplo (`{archivo}.ejemplo`, con marcadores). La configuración real y los secretos viven en el servidor.

**Forma de cada script:**

```bash
#!/usr/bin/env bash
# scripts/empaquetar.sh — Arma el paquete de despliegue de un commit.
#
# Uso: scripts/empaquetar.sh [--commit SHA] [--permitir-sucio]
# Códigos de salida: 0 correcto; 1 error; 2 uso incorrecto.
set -euo pipefail
```

```bash
# shellcheck shell=bash
# scripts/lib/venv.sh — Activa el entorno virtual. Se carga con source; no se ejecuta.
```

* **Encabezado:** `#!/usr/bin/env bash`, un comentario con la ruta del archivo (como la regla 8), el uso y los códigos de salida.
* **Modo estricto:** `set -euo pipefail` en todo script que se ejecuta. Los archivos de `scripts/lib/` solo definen funciones: empiezan con `# shellcheck shell=bash`, no tienen `set` y usan `return` en lugar de `exit`.
* **Códigos de salida:** 0 es correcto, 1 es error y 2 es uso incorrecto. Cualquier otro código se documenta en el encabezado.
* **Nombres:** minúsculas, números y guiones (`desplegar-produccion.sh`).
* **Variables:** la configuración entra por argumentos o por variables de entorno. Una variable obligatoria se lee con `"${NOMBRE:?falta NOMBRE}"`. Ningún script contiene secretos.
* **Archivos temporales:** se crean con `mktemp -d` y se borran con `trap 'rm -rf "$tmp"' EXIT`.
* **División:** un script de más de 400 líneas (sin contar vacías ni comentarios) pasa lo repetido a funciones de `scripts/lib/`, o su lógica a una CLI de Python.

* **Aislamiento de CI (`scripts/ci.sh`):** El ejecutor local/CI `scripts/ci.sh` corre la suite de pruebas en un entorno limpio mediante `env -i` (por ejemplo, `env -i PATH="$VENV_BIN:/usr/bin:/bin" HOME="$TMP_HOME" pytest`) para garantizar que ningún test dependa implícitamente de `.env`, credenciales locales ni variables de entorno del host.

**Verificación:**
* **shellcheck es obligatorio:** `shellcheck -x -S warning` sobre todo lo que listan `git ls-files '*.sh' '.githooks/*'`, nunca sobre una lista escrita a mano. Si shellcheck no está instalado, el CI falla. Cada `# shellcheck disable=` lleva en la línea anterior un comentario con el motivo.
* **`tests/scripts/test_convenciones.py` (pytest)** recorre los mismos archivos y verifica:
  * Que shellcheck pase con esas mismas opciones; sin shellcheck instalado, la prueba falla.
  * El encabezado y el modo estricto.
  * Que las bibliotecas no tengan `set` ni `exit`.
  * Los nombres y la ubicación.
  * El límite de 400 líneas.
  * Que no haya `python -c` ni heredocs de Python.
* **Comportamiento:** `tests/scripts/` prueba `scripts/` y `tests/deploy/` prueba `deploy/`. pytest ejecuta cada script con `subprocess` en un directorio temporal. Los comandos externos que tocan el exterior (`ssh`, `systemctl`, `git push`) se simulan con ejecutables falsos puestos primero en el `PATH`. Una prueba nunca toca un servidor real ni la red.


---

#### Documentación (`.md`)

La documentación del repo describe cómo es el sistema **hoy** y cómo se opera. Lo temporal (planes, diagnósticos, informes de cambios, reportes de sesión) no va en el repo.

**Raíz del repo (lista cerrada):**

| Archivo | Contiene | Se crea si |
| :--- | :--- | :--- |
| `README.md` | Qué es el sistema, cómo se arranca y dónde está el resto de la documentación | Siempre |
| `AGENTS.md` | Las instrucciones para agentes: comandos, flujo de ramas, qué no se toca sin aprobación | Siempre |
| `CLAUDE.md` | Solo una línea que remite a `AGENTS.md` | Una herramienta lo necesita |
| `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md` | Contribución, reporte de vulnerabilidades e historial de versiones | El proyecto los usa |

Ningún otro `.md` va en la raíz.

**`docs/`, por tipo:**

| Carpeta | Contiene | Nombre | Reglas |
| :--- | :--- | :--- | :--- |
| `docs/README.md` | El índice: un link a cada documento de `docs/`, con una línea que dice para qué sirve | — | Obligatorio si existe `docs/` |
| `docs/srs-spec-{proyecto}.md` | El SRS del proyecto, hecho a partir de esta plantilla | — | Cuando aplique |
| `docs/guias/` | Cómo hacer algo: despliegue, release, restauración de respaldos, runbooks | `{tarea}.md` | Pasos que se pueden seguir tal cual, y que siguen siendo ciertos |
| `docs/referencia/` | Cómo es algo: contratos de API, protocolos, modelo de datos, glosario | `{tema}.md` | Describe el estado actual, y se actualiza en el mismo commit que el código que describe |
| `docs/decisiones/` | Decisiones de arquitectura (ADR): contexto, decisión y consecuencias | `{NNN}-{tema}.md` | No se editan. Una decisión reemplazada recibe solo una línea al principio: `Reemplazada por [{NNN}](…)` |
| `docs/specs/` | Especificaciones de features (SDD) | `{tema}.md`, o `{NN}-{tema}.md` si se numeran | Describen qué se va a construir; al terminar la feature, lo vigente pasa a `referencia/` |

* Cada carpeta se crea cuando tiene al menos un documento.
* **Nombres:** minúsculas, números y guiones (`despliegue-produccion.md`).
* **Tamaño:** un documento de más de 400 líneas (sin contar vacías) se divide por tema. Los documentos generados (ej. un diagrama del modelo de datos) quedan exceptuados: llevan el comentario `<!-- GENERADO por {comando}: no editar -->` y un test verifica que coincidan con su generación.

**Temporales (`tmp/`):**
* Los planes, diagnósticos, informes y reportes de sesión van en `tmp/{tarea}/{documento}.md` (ej. `tmp/refactor-js/diagnostico.md`), con `{tarea}` igual al nombre de la rama o del issue.
* `tmp/` está en `.gitignore`: nada de `tmp/` va en git.
* Al cerrar la tarea:
  * Lo que sigue siendo cierto pasa a `guias/` o `referencia/`.
  * Una decisión pasa a `decisiones/`.
  * Lo que haya que comunicar va en la descripción del PR o del issue.
* `AGENTS.md` avisa que `tmp/` no es fuente de verdad.

**Contenido:**
* **Sin metadatos:** no hay front matter. El tipo sale de la carpeta, y la fecha sale de git o del número de la decisión. No hay líneas de "última actualización" escritas a mano.
* **Links relativos** al propio archivo (ej. `[deploy](../guias/deploy.md)`). Nunca `file:///`, rutas absolutas de una máquina ni anclas a líneas (`#L18`), que se corren con cada cambio. Un link que empieza con `/` (ej. `/contacto`) nombra una página del sitio y no se comprueba contra el repo.
* **Toda ruta que se nombra existe:** los links y las rutas del repo entre backticks (`src/…`, `scripts/…`, `docs/…`) apuntan a archivos que existen. Al mover o borrar un archivo, se actualizan en el mismo commit los documentos que lo nombran.
* **Un valor no se copia** (regla 4): un documento no repite valores de `data/` ni de `Settings`, sino que nombra el archivo o la variable y enlaza.

**Pruebas (`tests/docs/test_documentacion.py`, con pytest y sin dependencias nuevas):** sobre `git ls-files '*.md'`, verifica:
* La lista cerrada de la raíz, y que `CLAUDE.md` solo remita a `AGENTS.md`.
* Que cada `.md` de `docs/` esté en una carpeta de la tabla y tenga un nombre válido.
* Que `docs/README.md` enlace a todos los documentos de `docs/`, y a ninguno que no exista.
* Que los links relativos y las rutas entre backticks existan, y que no haya `file:///` ni anclas a líneas.
* Que ningún documento supere las 400 líneas, salvo los generados.
* Que ningún archivo de `tmp/` esté en git.
* Que ningún texto de los catálogos de `data/` aparezca en `docs/`.

Este spec y `docs/guia-andamiaje-proyectos.md`, que copia `init.sh`, están exentos de las reglas de nombre, links, rutas y tamaño: describen la plantilla con ejemplos. El SRS propio (`docs/srs-spec-{proyecto}.md`) las cumple.

---

### 4.4. Las Reglas Innegociables de Arquitectura

1. **Regla de Dependencia de Capas (Validada por AST):**
   * `domain` nunca importa de capas externas (`application`, `adapters`, `infrastructure`) ni de librerías externas: solo se permiten módulos de la biblioteca estándar (**stdlib**) e imports internos `src.domain.*` (**allowlist estricta**, en reemplazo de listas negras parciales).
   * `application` solo depende de la **stdlib**, `pydantic` y `domain` (**allowlist estricta**): ni `yaml`, ni `markdown`, ni clientes HTTP.
   * Ni `domain` ni `application` leen o escriben archivos (`open()`, `read_text()`): lo hace un gateway a través de un puerto (regla 3).
   * `adapters` depende de `application` y `domain` (nunca de `infrastructure` ni de FastAPI/ORM).
   * `infrastructure` aísla frameworks, bases de datos y librerías externas (admitiendo perfiles `fastapi/`, `cli/` o drivers técnicos `infrastructure/{tech}/` como `mqtt/` o `subprocess_runner/`).
2. **Archivos `__init__.py` de 0 Bytes:**
   * El 100% de los archivos `__init__.py` en `src/` y `tests/` deben estar completamente vacíos (0 bytes) para evitar dependencias circulares y efectos secundarios al importar módulos.
3. **Desacople Absoluto de Datos (`data/`):**
   * Fuentes de verdad estáticas y versionadas (JSON, Markdown, YAML) residen en `data/` desacopladas del código ejecutable.
   * Solo las lee un gateway de `adapters/` que implementa un puerto del dominio. El dominio recibe su contenido ya cargado como value objects (ej. `Catalogo`) y valida contra ellos, no contra tuplas globales.
   * Cada archivo se valida con un esquema estricto al cargarse: si no lo cumple, el sistema no arranca y el generador del sitio falla.
4. **Gobernanza Antialucinación de Parámetros Críticos:**
   * Precios, constantes de ingeniería y reglas tarifarias nunca se escriben a mano en el código fuente. Su lugar depende de cómo cambian:

     | El valor cambia | Ejemplos | Dónde vive |
     | :--- | :--- | :--- |
     | Por una decisión del negocio | Catálogo de productos, medidas, materiales, mínimos y máximos de pedido, límites de una máquina | `data/{tema}.yaml`, versionado (regla 3) |
     | Según el entorno | URLs, credenciales, límites distintos en desarrollo y producción | `Settings` |
     | Sin despliegue | Precios de un ERP, stock, cotizaciones | Base de datos o servicio externo, a través de un puerto |
     | Nunca | Conversiones de unidades (`MM_POR_CM`), topes técnicos contra valores absurdos | Código, como constante con nombre |

   * Las fórmulas son código del dominio (`services.py`); sus parámetros siguen esta tabla.
   * **Un valor no se copia:** ni en otro archivo de Python, ni en plantillas, ni en JS. Las plantillas y el JS lo reciben del generador (ver "Plantillas con Jinja2").
5. **Controladores Delgados (*Thin Controllers*):**
   * Los routers en `infrastructure/fastapi/routers/` y los comandos en `infrastructure/cli/` no contienen lógica de negocio, no importan ORMs ni llaman directamente a `domain/*/services`; delegan exclusivamente en `adapters/controllers/` o `application/use_cases/` (solo `infrastructure/composicion/` y `dependencies` arman e inyectan dependencias).
6. **Imports Absolutos:**
   * Prohibidos los imports relativos (`from . import ...` o `from .. import ...`). Se exige siempre sintaxis absoluta `from src....`.
7. **Tipado Estricto Exhaustivo:**
   * Prohibido el uso de `Any` (`typing.Any`) y de colecciones sin parametrizar (*bare collections* como `list`, `dict`, `set`, `tuple` sin `[...]`) en todo `src/`, salvo `Any` en `src/adapters/` con `# any-justified: {motivo}` en la misma línea, verificado por `test_no_any_and_no_bare_collections`.
   * Toda función y método en `domain` y `application` debe especificar tipos de parámetros y retorno explícitos validados por Pyright, incluyendo `__post_init__(self) -> None`.
8. **Cabecera de Path Relativo (Trazabilidad):**
   * Todo archivo fuente `.py` en `src/` y `tests/` debe comenzar con un docstring o comentario indicando su ruta relativa exacta respecto a la raíz del repositorio (e.g. `"""src/main.py — ..."""` o `"""tests/test_architecture.py — ..."""`). Se excluyen terminantemente los archivos `__init__.py` que deben tener exactamente 0 bytes según la Regla 2.

9. **Excepciones Declaradas, No Ocultas:**
   * **El árbol se verifica:** cada archivo de `src/` y `tests/` coincide con un patrón del árbol de 4.2 (`ARBOL`, dentro de `tests/test_architecture.py`), o está declarado como excepción. Los marcadores del árbol (`{bounded_context}`, `{driver}`, `{tema}`) aceptan cualquier nombre válido. El resto del repo lo cubren sus propias reglas: la lista cerrada de la raíz, `docs/` (ver "Documentación") y los scripts (ver "Scripts de shell").
   * **Cada excepción exime de una sola regla**, y se declara en `tests/excepciones.py`, la única lista de excepciones del proyecto. La usan todos los tests: `test_architecture.py`, `test_documentacion.py`, `test_css.py`, `test_convenciones.py` y los demás.

     ```python
     """tests/excepciones.py — Excepciones declaradas a las reglas del spec (regla 9)."""

     from dataclasses import dataclass


     @dataclass(frozen=True)
     class Excepcion:
         regla: str   # Nombre del test que exime (ej. "test_arbol_canonico")
         ruta: str    # Archivo o carpeta, relativo a la raíz; una carpeta termina en "/"
         motivo: str  # Por qué no cumple todavía
         issue: str   # URL del issue que sigue la deuda


     EXCEPCIONES: tuple[Excepcion, ...] = (
         Excepcion(
             regla="test_arbol_canonico",
             ruta="src/infrastructure/operacion/",
             motivo="Scripts programados anteriores al spec; pasan a infrastructure/cli/.",
             issue="https://github.com/{organizacion}/{repo}/issues/{numero}",
         ),
     )
     ```

   * **Cada excepción es válida:** su `regla` es el nombre de un test que existe, su `ruta` existe, su `issue` es la URL de un issue y no hay dos excepciones iguales. Lo verifica `test_excepciones_validas`.
   * **Las excepciones caducan solas:** cada test, al terminar, falla si una excepción de su regla no se usó, porque la ruta ya cumple o ya no existe. El mensaje pide borrarla. Así la lista solo tiene deuda real.
   * `tests/excepciones.py` se crea con la primera excepción. Sin el archivo, no hay excepciones.

10. **Jinja2 Solo en `infrastructure/plantillas/` (cuando aplique, parametrizado por `jinja2_mode`):**
   * El comportamiento se parametriza en `pyproject.toml` mediante `[tool.architecture] jinja2_mode = "ssg" | "ssr"` (por defecto `"ssg"`).
   * En modo **`"ssg"`** (por defecto): solo `src/infrastructure/plantillas/` importa `jinja2`, su entorno usa `StrictUndefined`, los gateways y la CLI reciben `renderizar` por constructor o argumento, y quedan prohibidos `fastapi.templating`, `Jinja2Templates` y `TemplateResponse`.
   * En modo **`"ssr"`** (opt-in explícito): se permite `fastapi.templating`, `Jinja2Templates` y `TemplateResponse` **únicamente** en `src/infrastructure/fastapi/` o `src/infrastructure/plantillas/`, manteniendo obligatorio `undefined=StrictUndefined`.
   * En ambos modos, ningún texto literal de `src/` contiene `<!DOCTYPE` ni `<html` (sin distinguir mayúsculas): un documento HTML completo sale de una plantilla con autoescape. Los fragmentos armados en Python escapan cada valor con `html.escape`, que sigue permitido.

---

## 5. Gobernanza Normativa, Calidad & Matriz de Pruebas

### 5.1. Filosofía de Desarrollo Asistido por Agentes IA ("The Constraint Gauntlet")
> *"Mi estrategia actual es no leer el código generado por mis agentes. Lo que hago en su lugar es rodearlos de **restricciones extremas**: Unit tests, QA procedures, métricas de calidad, mutation testing, coverage... Tengo muy alta confianza en el código porque tiene que superar todo mi guantelete de restricciones."*  
> — **Robert C. Martin ("Uncle Bob")**

Bajo este paradigma, el equipo de ingeniería y los agentes de IA operan dentro de un marco de verificación estricto, automatizado y determinista donde ningún código se fusiona a producción sin superar el 100% de los invariantes formales.

### 5.2. Las 19 Baterías del Guantelete (`tests/test_architecture.py`)
1. **`test_no_hardcoded_secrets`:** Detecta y bloquea contraseñas, tokens JWT, API keys o connection strings quemadas en código fuente.
2. **`test_no_raw_sql_formatting`:** Prohíbe f-strings, concatenación, `%` y `.format()` en `text(...)`, también como `sa.text(...)` o con alias, para mitigar vectores de SQL Injection (OWASP).
3. **`test_no_os_environ_direct_access`:** Prohíbe el acceso directo a `os.environ` u `os.getenv` en todo `src/`, también con alias o con `from os import getenv`. En `src/infrastructure/settings/config.py` el entorno entra por los campos de `Settings(BaseSettings)`, que validan tipo y presencia.
4. **`test_domain_isolation`:** Garantiza que el Core de Dominio (`src/domain`) sea 100% puro mediante **allowlist estricta**: solo puede importar módulos de `stdlib` e imports internos `src.domain.*` (reemplaza el enfoque de blocklist). Tampoco puede leer o escribir archivos.
5. **`test_application_and_adapters_layers`:** Valida la regla de dependencia de capas (Application desacoplada y Thin Controllers sin acceso a ORMs ni saltos de capa). En `src/application` aplica una **allowlist estricta** (stdlib, `pydantic`, `src.domain` y `src.application`) y prohíbe leer o escribir archivos. En `src/adapters` prohíbe importar `fastapi`, `starlette`, `src.infrastructure`, `src.main`, ORMs (`sqlalchemy`, `sqlmodel`, `tortoise`) y drivers de base de datos (`pymysql`, `psycopg`, `psycopg2`, `asyncpg`), y en `src/infrastructure/fastapi/routers/` y `src/infrastructure/cli/` prohíbe importar `src.domain.*.services` directamente (deben entrar por `application/use_cases/` o `adapters/controllers/`).
6. **`test_function_return_types`:** Exige que el 100% de las funciones y métodos en `src/domain` y `src/application` declaren tipo de retorno explícito (`-> Type`), incluyendo `__post_init__(self) -> None`.
7. **`test_function_arg_types`:** Exige que todos los parámetros de funciones en `domain` y `application` declaren Type Annotations, incluidos los de solo nombre, `*args` y `**kwargs`.
8. **`test_init_files_must_be_empty`:** Comprueba que todos los `__init__.py` en `src/` y `tests/` tengan exactamente 0 bytes (sin código, docstrings ni imports).
9. **`test_no_relative_imports`:** Prohíbe imports relativos en `src/` (`from . import ...` o `from .. import ...`), obligando al uso de imports absolutos (`from src...`).
10. **`test_no_unstructured_prints`:** Prohíbe llamadas a `print()` en código de producción (`src/`), exigiendo logging formal.
11. **`test_relative_path_headers`:** Exige que todo archivo `.py` en `src/` y `tests/` comience con un docstring o comentario con su ruta relativa exacta (excluyendo `__init__.py` que debe tener 0 bytes).
12. **`test_arbol_canonico`:** Exige que cada archivo de `src/` y `tests/` coincida con un patrón del árbol de 4.2 (incluidos perfiles `fastapi`, `cli` e `infrastructure/{tech}/`) o esté declarado como excepción (regla 9).
13. **`test_excepciones_validas`:** Exige que cada excepción de `tests/excepciones.py` nombre un test que existe, una ruta que existe y la URL de un issue, sin duplicados (regla 9).
14. **`test_sin_carpetas_vacias`:** Prohíbe `.gitkeep`, `.keep` y paquetes con solo `__init__.py`, salvo las excepciones declaradas (ver "Carpetas vacías").
15. **`test_ports_hygiene`:** Exige que `domain/*/ports.py` solo declare `Protocol`/`ABC` (sin `@dataclass`/VOs) y use el sufijo canónico `*Port` (aceptando `*Repository` y `*Gateway` por compatibilidad).
16. **`test_jinja2_isolation`:** Aplica cuando el proyecto usa Jinja2 o plantillas en FastAPI, parametrizado por `[tool.architecture] jinja2_mode = "ssg" | "ssr"` en `pyproject.toml` (por defecto `"ssg"`). En `"ssg"` exige aislamiento estricto en `src/infrastructure/plantillas/` y prohíbe `TemplateResponse`/`Jinja2Templates`; en `"ssr"` habilita `fastapi.templating`/`Jinja2Templates`/`TemplateResponse` únicamente en `src/infrastructure/fastapi/` o `src/infrastructure/plantillas/`. En ambos modos exige `undefined=StrictUndefined` y bloquea `<!DOCTYPE`/`<html` literal en `src/` (regla 10).
17. **`test_no_any_and_no_bare_collections`:** Prohíbe el uso de `Any` y de colecciones sin parametrizar (`list`, `dict`, `set`, `tuple` sin `[...]`) en todo `src/`. `Any` solo se admite en `src/adapters/`, con el motivo en la misma línea: `# any-justified: {motivo}` (regla 7).
18. **`test_no_absolute_external_paths_in_tests`:** Prohíbe rutas absolutas de una máquina en `tests/`: las pruebas usan `tmp_path` o rutas relativas a la raíz.
19. **`test_no_unparseable_files`:** Exige que todo `.py` de `src/` y `tests/` se pueda analizar. Las demás reglas omiten lo que no se puede analizar, así que un archivo con un error de sintaxis pasaría sin revisión.

### 5.3. Detección Determinística de Código Muerto y Sobreingeniería (`tests/test_clean_design.py`)
Complementando el Guantelete y el detector de Componentes Dios, el archivo `tests/test_clean_design.py` analiza el AST local ($0 tokens) para evitar los sesgos de sobreingeniería y código residual típicos de agentes IA:
1. **`UNREACHABLE_FILE`:** Detecta archivos `.py` huérfanos en `src/` no alcanzables mediante el Grafo de Alcance desde `main.py` ni desde suites de tests.
2. **`GHOST_INTERFACE`:** Alerta cuando un `Protocol` o `ABC` tiene solo una implementación concreta en `src/` (y 0 mocks en `tests/`), aplicando YAGNI.
3. **`MIDDLE_MAN_METHOD`:** Identifica métodos que solo delegan argumentos de forma idéntica en otro objeto sin aportar valor ni lógica.
4. **`DEEP_INHERITANCE`:** Detecta árboles de herencia con profundidad superior a 2 niveles (`DIT > 2`), promoviendo composición.
5. **`ORPHAN_PRIVATE_SYMBOL`:** Identifica funciones, clases o métodos privados declarados pero nunca referenciados en el módulo. No cuenta los que registra un decorador (ej. `@field_validator`).
6. **`SPECULATIVE_MICRO_FILE`:** Detecta archivos micro-fragmentados (< 10 LOC) que dispersan el contexto sin justificación.

Soporta ejecución humana (`python3 tests/test_clean_design.py`), modo estricto para CI (`--strict`) y salida estructurada para agentes IA (`--json`).

**Baseline Opcional en Modo Ratchet (`specs/diseno_baseline.json`):** tanto `test_clean_design.py` como `test_god_components.py` pueden operar contra un archivo opcional `specs/diseno_baseline.json` para adoptar el guantelete de forma incremental en proyectos existentes. Bajo modo *ratchet*, el conteo de hallazgos registrados **solo puede disminuir** (nunca crecer); cualquier incremento o nuevo hallazgo falla en CI/`--strict`.

### 5.4. Estándares de Calidad, Trazabilidad & Commits Atómicos
* **Marco de Referencia:** Alineación con buenas prácticas de calidad de producto (ISO/IEC 25010) y seguridad de la información (ISO/IEC 27001).
* **Gobernanza Opcional de Licencias / SPDX:** En proyectos que requieran cumplimiento legal o distribución regulada, se habilita de forma opcional el uso de cabeceras `SPDX-License-Identifier` en archivos fuente y la auditoría automatizada de licencias de dependencias (ej. `reuse lint`, `pip-licenses` o `licensecheck`) dentro del pipeline de CI.
* **Lineamiento de Commits Atómicos (Principio de Responsabilidad Única en Git):**
  * **Una Unidad Lógica por Commit:** Cada commit debe representar un cambio único, autocontenido, indivisible y con propósito claro. Queda estrictamente prohibido agrupar en un único commit features nuevas, refactorizaciones, corrección de bugs no relacionados y ajustes de formato cosmético.
  * **Integridad del Repositorio:** Cada commit individual debe dejar el proyecto en un estado compilable, estable y pasando el 100% de la suite de tests y linters (cero commits con código roto o a medio implementar).
  * **Aislamiento para Bisect y Revert:** La granularidad atómica asegura que cualquier regresión se aísle inmediatamente mediante `git bisect` y pueda revertirse con `git revert` limpiamente sin efectos secundarios ni destrucción de código colateral.
  * **Regla del Conector "Y" (*And Rule*):** Si la descripción del commit necesita la conjunción "y" o "además" para describir lo realizado (e.g. `feat: add user login and fix footer style`), el commit NO es atómico y debe dividirse en micro-commits independientes.
* **Convención Estricta de Mensajes ([Conventional Commits](https://www.conventionalcommits.org/)):**
  * **Estructura Obligatoria:** `<tipo>(<alcance opcional>): <descripción concisa e imperativa>`
  * **Tipos Permitidos:**
    * `feat`: Nueva funcionalidad para el usuario o sistema.
    * `fix`: Corrección de un defecto o bug.
    * `refactor`: Cambio estructural de código sin alteración de funcionalidad externa ni adición de features/fixes.
    * `test`: Creación o modificación de pruebas unitarias, de integración o de arquitectura.
    * `docs`: Cambios exclusivos en documentación, especificaciones o comentarios.
    * `chore`: Mantenimiento de configuración, dependencias o herramientas sin impacto en código de producción.
    * `perf`: Optimizaciones de rendimiento o uso eficiente de memoria/recursos.

### 5.5. Matriz de Verificación Automatizada Previa a Despliegues

Todos los cambios deben superar el 100% de la siguiente batería de comandos antes de integrarse a la rama principal o desplegarse a producción:

```bash
# 1. Linter y Verificación de Formato
ruff check .
ruff format --check .

# 2. Análisis Estático de Tipos Estricto (Pyright sobre src/ y Mypy estricto sobre src/ y tests/)
pyright src/
mypy --strict src tests

# 3. Validación de Arquitectura y Guantelete de Restricciones (AST)
python3 tests/test_architecture.py

# 4. Auditoría de Componentes Dios (Monolitos) y Sobreingeniería (YAGNI & Dead Code)
python3 tests/test_god_components.py --strict
python3 tests/test_clean_design.py --strict

# 5. Suite Completa de Pruebas en Pytest con Cobertura y Aislamiento de Entorno (env -i)
scripts/ci.sh   # o: env -i PATH="$PWD/.venv/bin:/usr/bin:/bin" pytest --cov=src --cov-branch --maxfail=1 --disable-warnings -v

# 6. JavaScript del sitio (cuando aplique): lint y pruebas con Node; sin Node, este paso falla
npm ci --prefix scripts/node
scripts/node/node_modules/.bin/eslint -c scripts/node/eslint.config.mjs static/js
node --test tests/frontend/js/*.test.mjs

# 7. Scripts de shell (cuando aplique); sin shellcheck, este paso falla
git ls-files -z '*.sh' '.githooks/*' | xargs -0 shellcheck -x -S warning
```

### 5.6. Configuración del Editor (Pylance / VS Code) y Archivos Requeridos

Todo repositorio debe incluir la configuración base alineada con `template/` (`pyrightconfig.json`, `.vscode/settings.json`, `README.md` y `AGENTS.md`) para garantizar que el LSP del editor (Pylance) y el análisis estático de CI (Pyright) emitan **exactamente los mismos diagnósticos**:

1. **`pyrightconfig.json` (raíz)** — configura Pyright/Pylance:
   ```json
   {
     "include": ["src"],
     "exclude": ["tests", ".venv", "**/__pycache__", "**/node_modules"],
     "venvPath": ".",
     "venv": ".venv",
     "typeCheckingMode": "standard",
     "pythonVersion": "3.10"
   }
   ```
2. **`.vscode/settings.json`** — alinea Pylance con la misma exclusión:
   ```json
   {
     "python.analysis.exclude": ["tests", ".venv", "**/__pycache__"]
   }
   ```
3. **`pyproject.toml` (`[tool.mypy]`, `[tool.coverage.*]`, `[tool.architecture]`)** — estandariza tipos estrictos, cobertura con ramas y modo Jinja2:
   ```toml
   [tool.mypy]
   strict = true
   files = ["src", "tests"]

   [tool.coverage.run]
   branch = true
   source = ["src"]

   [tool.coverage.report]
   fail_under = 85 # Umbral sugerido ≥ 85–93%; admite bloqueo monotónico (ratchet) en CI

   [tool.architecture]
   jinja2_mode = "ssg" # "ssg" (por defecto) o "ssr"
   ```

**Motivación:** Pylance analiza archivos abiertos explícitamente aunque estén en el `exclude` de `pyrightconfig.json`. Sin `.vscode/settings.json`, los archivos de `tests/` emiten falsos positivos en el editor que no existen en CI — por ejemplo, los stubs de SQLAlchemy tipan `Model.__table__` como `FromClause`, por lo que `Model.__table__.create(engine)` se marca como error pese a ser válido en runtime.

**Reglas innegociables:**
- La exclusión de `tests/` del análisis de tipos es **deliberada** (los tests ejercitan ORMs en runtime). No debe "corregirse" con `cast(Any, ...)`, `# type: ignore` ni `# noqa`.
- El `.vscode/settings.json` **debe versionarse**: en `.gitignore` usar el patrón `.vscode/*` (ignora el contenido) seguido de `!.vscode/settings.json` (re-incluye el archivo). Nunca ignorar el directorio con `.vscode/`, ya que Git no desciende a directorios ignorados.
- `pyright` en CI debe ejecutarse como `pyright src/` (o confiar en el `exclude` de `pyrightconfig.json`); nunca sobre `tests/`.
