# D-ARQ-001 — Arquitectura SiCheck

> **Estilo (Cristiá):** Cliente–Servidor de Tres Capas (capas lógicas, §8 del catálogo)  
> Fuente de clase: *Catálogo incompleto de estilos arquitectónicos* (Maximiliano Cristiá, FCEIA-UNR) · https://www.fceia.unr.edu.ar/ingsoft/estilos-cat.pdf  
> Diagramas:  
> - Estructura (capas + conectores): [`d_arq_001_cliente_servidor_capas.puml`](../../diagrams/plantuml/d_arq_001_cliente_servidor_capas.puml)  
> - Flujo: [`d_arq_001_flujo_comunicacion.puml`](../../diagrams/plantuml/d_arq_001_flujo_comunicacion.puml)

---

## Qué se documenta

Arquitectura = **componentes** (cuadrados) + **conectores** (flechas).  
Al mirar el diagrama debe quedar claro el **estilo**, las **capas** y **quién es cliente de quién**.

| Vista | Qué muestra |
|-------|-------------|
| **Estructura (estática)** | Capas (paquetes), componentes, conectores y flechas gruesas cliente → servidor entre capas |
| **Flujo** | Quién inicia la comunicación (pedido → respuesta) |
| **Asignación de módulos** | En qué capa vive cada módulo del código y por qué (Cristiá §8.11) |

---

## Estilo elegido

**Cliente–Servidor de Tres Capas** (cliente–servidor de *n* capas lógicas).

No es “control de procesos” del catálogo: SiCheck es un sistema **distribuido C/S**, con la lógica de negocio en el servidor y varios clientes que solo presentan y capturan datos.

### Capas lógicas (Cristiá §8.6.2) → SiCheck

El catálogo describe cuatro capas lógicas. SiCheck las agrupa en tres capas del diagrama; el mapeo es:

| Capa lógica (Cristiá) | Capa en el diagrama | Componentes en SiCheck |
|-----------------------|---------------------|------------------------|
| **LP** Lógica de Presentación | Presentación (clientes) | Web (dueño/supervisor), Móvil (empleado), Kiosco (tablet de sede). Claude/MCP: cliente de solo lectura, prototipo (ver nota) |
| **LN** Lógica de Negocio | Aplicación (servidor) | API SiCheck (FastAPI): `routers/*` (HTTP) + `services/*` (reglas) |
| **LPD** Lógica de Procesamiento de Datos | Datos y servicios externos | Acceso a datos (SQLAlchemy: `models.py`, `database.py`) |
| **DBMS** | Datos y servicios externos | PostgreSQL |
| *(externo a las 4 capas)* | Datos y servicios externos | AWS Rekognition + S3 (identidad facial y foto de enrolamiento) · Object Storage de Neon (documentos de novedades) · OpenAI (IA anomalías, opcional) · Google Maps (autocompletar direcciones de sedes, opcional; lo llama el navegador del dueño) |

> **Nota MCP:** el conector Claude/MCP figura en los CU (`CU-MCP-001/002`) y en el diagrama como cliente de solo lectura. Al 26/11/2026 existe un **prototipo implementado** del servidor MCP en la carpeta `mcp/` (TypeScript; 7 herramientas de solo lectura para dueño/supervisor, autenticación OAuth contra el login de SiCheck, consulta la API REST). **No está desplegado en el VPS de producción**: se ejecuta solo en entorno local/demo.

### Jerarquía entre capas (quién es cliente de quién)

Regla de Cristiá: cada capa **ofrece** servicios a la capa superior y **consume** servicios de la inferior. Solo se habla con la capa **adyacente**.

| Capa | Es cliente de | Es servidor de |
|------|---------------|----------------|
| **Presentación** | Aplicación (API) | — |
| **Aplicación (LN)** | Datos (LPD) y servicios externos | Presentación |
| **Datos (LPD + DBMS)** | — | Aplicación |

Flechas gruesas del diagrama: `Presentación ==> Aplicación` y `Aplicación ==> Datos`.  
Flechas finas: conectores concretos (HTTPS/REST, SQL, SDK).

### Modelo computacional subyacente

Los clientes (PWA y kiosco) inician pedidos HTTP a la API. La API los resuelve consultando a la base de datos y, cuando corresponde, a los servicios externos (AWS, Neon Storage, OpenAI), y devuelve la respuesta al cliente. Los pedidos son síncronos (pedido/respuesta) y concurrentes: cada uno se atiende de forma independiente y la API no guarda estado de sesión entre pedidos, porque el token viaja en cada uno.

---

## Asignación de módulos a capas (Cristiá §8.11)

Cristiá pide documentar **a qué capa pertenece cada módulo** y **por qué**.

| Módulo / artefacto | Capa | Justificación |
|--------------------|------|---------------|
| `frontend/src` (pantallas UI-*, PWA) | Presentación | Solo renderiza y captura; no decide reglas de fichada |
| `backend/app/routers/*` | Aplicación (LN) | Puerta HTTP: valida sesión, delega en services y responde JSON |
| `backend/app/auth.py` | Aplicación (LN) | Sesión JWT antes de cualquier servicio de negocio |
| `backend/app/services/punch_validation_chain.py` | Aplicación (LN) | Reglas de check-in/out (CoR). Debe ejecutarse en servidor para no depender del cliente |
| `backend/app/services/attendance_status.py`, `overtime_rules.py`, `punch_corrections.py`, `punch_inconsistencies.py` | Aplicación (LN) | Reglas de negocio: estado, horas, correcciones, anomalías |
| `backend/app/services/face_rekognition.py` | Aplicación (LN) → externo | Adapter al SDK AWS; las credenciales no van al cliente |
| `backend/app/services/anomaly_ai.py` | Aplicación (LN) → externo | Adapter a OpenAI; solo sugiere, no muta fichadas |
| `backend/app/services/payroll_export.py`, `custom_export.py` | Aplicación (LN) | Formato de salida (Adapter export) |
| `backend/app/models.py`, `database.py` | Datos (LPD) | Acceso a persistencia; único lugar que conoce el esquema relacional |
| `backend/migrations/*.sql` | Datos (DBMS) | Estructura física de la BD |
| PostgreSQL | Datos (DBMS) | Almacenamiento permanente |

---

## Protocolos y tecnología (Cristiá §8.11)

### Protocolos por conector

| De → A | Protocolo | Detalle |
|--------|-----------|---------|
| Cliente web/móvil/kiosco → API | HTTPS / REST (JSON) | Pedido sincrónico; cliente inicia. Auth: JWT (`python-jose`) |
| Claude/MCP → API | HTTPS / MCP + OAuth | **Prototipo local** (ver nota) |
| API → PostgreSQL | SQL (psycopg2 + SQLAlchemy 2.0) | Sesión por pedido |
| API → AWS Rekognition / S3 | HTTPS / SDK boto3 | Enrolamiento y comparación facial |
| API → Object Storage (Neon) | HTTPS / API S3 (boto3) | Documentos de novedades |
| API → OpenAI | HTTPS / API | Opcional; requiere `OPENAI_API_KEY` |
| Navegador (dueño) → Google Maps | HTTPS / script del navegador | Opcional; autocompletar direcciones de sedes. **Excepción al invariante de capas adyacentes**: es un COTS de terceros llamado desde el cliente; no recibe datos de empleados. Requiere `REACT_APP_GOOGLE_MAPS_API_KEY` |

### Inventario de tecnología

| Componente | Tecnología | Versión / nota |
|------------|------------|----------------|
| Front (PWA) | React + react-router, axios, Leaflet (mapa), driver.js (tour) | `frontend/package.json` (CRA) |
| API | FastAPI + Uvicorn | fastapi 0.104.1 · uvicorn 0.24 |
| ORM | SQLAlchemy | 2.0.23 |
| BD | PostgreSQL | driver psycopg2-binary 2.9.9 |
| Facial / IA / documentos | boto3 (AWS Rekognition y S3; Object Storage de Neon) · OpenAI | boto3 1.35.99 |
| Direcciones | Google Maps JS API (Places, Geocoder) en el navegador | Opcional |
| Exportación | fpdf2 · pypdf · pymupdf | PDF / lectura de documentos |
| Tests (V&V) | pytest + pytest-cov | `backend/tests/` |
| Despliegue | Docker en VPS + Nginx (SPA + proxy) + certbot | `deploy/update.sh` |

---

## Comportamiento (flujo de comunicación)

Ver [D-ARQ-001b](../../diagrams/plantuml/d_arq_001_flujo_comunicacion.puml).

1. El cliente (Presentación) envía un pedido HTTPS a la API.
2. La API (Aplicación) valida sesión y corre las reglas del servicio.
3. Si necesita datos, consulta a la capa Datos (SQL); si necesita identidad o IA, llama al servicio externo.
4. La API responde JSON; el cliente actualiza la pantalla.

---

## Oral (una frase)

> “SiCheck es **cliente–servidor de tres capas**: los clientes (web, móvil y kiosco) solo presentan y capturan datos; la API concentra las reglas de negocio, persiste en Postgres a través de SQLAlchemy y llama a servicios externos (facial / IA) cuando hace falta. Cada capa solo habla con la adyacente.”

---

## Diagramas

### Estructura (estática) — capas, componentes y conectores

![D-ARQ-001 estructura Cliente-Servidor 3 capas](../../diagrams/plantuml/d_arq_001_cliente_servidor_capas.svg)

### Flujo de comunicación — pedido / respuesta

![D-ARQ-001b flujo de comunicación](../../diagrams/plantuml/d_arq_001_flujo_comunicacion.svg)

### Despliegue

Dónde corre cada componente (VPS, Docker, Neon, AWS): ver [D-ARQ-002 — Despliegue](./d_arq_002_despliegue.md).
