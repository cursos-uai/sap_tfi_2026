# D-ARQ-002 — Despliegue de SiCheck

> **Vista:** despliegue (nodos físicos o de ejecución, artefactos instalados y conexiones).
> **Complementa a:** [D-ARQ-001](./d_arq_001_cliente_servidor_capas.md) (capas lógicas). D-ARQ-001 dice *qué* componentes hay; este documento dice *dónde corren*.
> **Diagrama:** [`d_arq_002_despliegue.puml`](../../diagrams/plantuml/d_arq_002_despliegue.puml)
> **Fuentes en el repositorio:** `deploy/update.sh` · `deploy/Dockerfile.api` · `deploy/nginx/sicheck.sicorpsrl.com.ar.conf` · `deploy/env.example` · `backend/app/config.py`

---

## Diagrama

![D-ARQ-002 despliegue](../../diagrams/plantuml/d_arq_002_despliegue.svg)

---

## Nodos y artefactos

| Nodo | Qué es | Artefactos instalados | Cómo llega ahí |
|------|--------|-----------------------|----------------|
| PC / notebook (dueño, supervisor) | Navegador web | SPA React (`frontend/build`) | El navegador la descarga desde Nginx |
| Celular (empleado) | Navegador web; se puede instalar como PWA | La misma SPA | Idem |
| Tablet de sede (kiosco) | Navegador web, emparejado con la sede por un código | La misma SPA en modo kiosco | Idem |
| VPS Linux · `sicheck.sicorpsrl.com.ar` | Único servidor propio | Nginx y el contenedor `sicheck-api` | `./deploy/update.sh` ejecutado en el VPS |
| Nginx | Servidor web y reverse proxy (TLS con certbot) | Sitio estático en `/var/www/sicheck` (SPA, `/atlas`, `/iconix`) y reglas de proxy | `update.sh` copia el build y la documentación |
| Contenedor `sicheck-api` | Docker, imagen `python:3.11-slim`, `--restart unless-stopped` | API FastAPI con Uvicorn (`main.py` y `backend/`), puerto interno 8000 publicado solo en `127.0.0.1:5004` | `docker build` y `docker run` dentro de `update.sh` |
| Neon (nube) | Servicio gestionado | PostgreSQL (plan gratuito) y Object Storage compatible con S3 (documentos de novedades) | Se configura por `DATABASE_URL` y las variables `AWS_*` del `.env` |
| AWS (nube) | Servicio gestionado | Rekognition (comparar y detectar rostros) y un bucket S3 con la foto de enrolamiento | Variables `FACE_AWS_*` y `AWS_FACE_S3_BUCKET` |
| OpenAI API | Servicio externo, **opcional** | Modelo `gpt-4o-mini` (por defecto, configurable) para sugerir causas de anomalías | Solo si existe `OPENAI_API_KEY` |
| Google Maps JS API | Servicio externo, **opcional** | Autocompletar direcciones al configurar sedes (se carga en el navegador) | Clave en el build (`REACT_APP_GOOGLE_MAPS_API_KEY`) |
| Claude + servidor MCP | **Prototipo local, no desplegado en el VPS** | Servidor MCP (carpeta `mcp/`, 7 herramientas de solo lectura) | Se ejecuta solo en entorno local o de demostración |

## Conexiones

| De → A | Protocolo | Detalle |
|--------|-----------|---------|
| Navegadores → Nginx | HTTPS, puerto 443 | El cliente inicia siempre el pedido. TLS termina en Nginx (REQ-NFUN-005) |
| Nginx → API | HTTP en el mismo servidor, `127.0.0.1:5004` → contenedor `:8000` | Solo las rutas `/auth`, `/attendance`, `/management`, `/dm`, `/health`, `/pre-liquidations`, `/export-templates`, `/docs`, `/redoc` y `/openapi.json`. El resto lo resuelve el sitio estático. A la API solo se llega a través de Nginx |
| API → PostgreSQL (Neon) | SQL sobre TLS (`sslmode=require`) | SQLAlchemy con psycopg2, una sesión por pedido |
| API → Object Storage (Neon) | HTTPS, API S3 con boto3 | Carga de documentos de novedades |
| API → Rekognition y S3 (AWS) | HTTPS, boto3 | Enrolamiento y comparación facial; las credenciales nunca llegan al cliente |
| API → OpenAI | HTTPS | Opcional; solo sugiere, no modifica fichadas |
| Navegador → Google Maps | HTTPS, script del navegador | Opcional |
| Claude/MCP → Nginx | HTTPS con OAuth, solo lectura | Prototipo; hoy no hay instancia publicada |

## Requisitos que cubre esta vista

| REQ | Cómo se ve en el despliegue |
|-----|------------------------------|
| REQ-NFUN-005 | TLS terminado en Nginx; la API escucha solo en `127.0.0.1` |
| REQ-NFUN-006 | Los secretos entran por `deploy/.env` (`--env-file`), no están en el repositorio ni en la imagen |
| REQ-NFUN-022 | `GET /health` y `--restart unless-stopped` en el contenedor |
| REQ-NFUN-030 | PostgreSQL gestionado por Neon |
| REQ-NFUN-033 | **Pendiente:** el respaldo automático diario depende del plan pago de Neon |

## Límites conocidos del despliegue actual

- Hay **un solo VPS** con un solo contenedor de API: no hay redundancia ni balanceo. Es suficiente para la etapa piloto.
- La base corre en el **plan gratuito de Neon**; el respaldo diario con restauración probada (REQ-NFUN-033) está pendiente.
- El servidor MCP **no está desplegado**; solo existe como prototipo local.
- Neon aparece dos veces (PostgreSQL y Object Storage) y AWS aparece una vez (facial): son proveedores distintos con credenciales distintas (`AWS_*` de Neon y `FACE_AWS_*` de AWS).
