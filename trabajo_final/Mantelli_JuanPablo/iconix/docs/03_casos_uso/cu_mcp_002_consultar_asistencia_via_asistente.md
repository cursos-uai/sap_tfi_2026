# CU-MCP-002 — Consultar asistencia vía asistente

## Nombre

**Obtener activos, tablero y horas del equipo mediante Claude + MCP**

## Objetivo

Con **SesiónMCP** autorizada (`CU-MCP-001`), el **Dueño** o **Supervisor** **consulta** en lenguaje natural (vía **Asistente Claude**) los mismos datos operativos que en SiCheck web: quién está activo, tablero del día y resumen/reporte de horas — **sin** fichar ni mutar datos.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** / **Supervisor** | Formula la pregunta en Claude; interpreta el dashboard/texto que Claude arma. |
| **Asistente Claude** | Elige tools MCP, pasa filtros (`factory_name`, fechas) y sintetiza la respuesta. |
| **Conector MCP** | Expone tools y traduce a API SiCheck con el `sicheck_token` de la sesión. |
| **Sistema SiCheck** | Calcula tablero/horas (misma lógica que `CU-SUP-001` / `CU-SUP-005`). |

## Disparador

El caso de uso comienza cuando el **Dueño** o **Supervisor** formula una pregunta de asistencia u horas en lenguaje natural al **Asistente Claude**.

## Pre-condición

- `CU-MCP-001` completado (sesión válida o refresh OK).
- El usuario ve las tools en el conector (si Claude cacheó un catálogo viejo: reconectar + chat nuevo).

## Post-condición

- Claude recibió JSON de consulta (activos / tablero / horas / reporte).
- **No** se creó ni modificó **Fichada**, novedad ni configuración.
- El “día” laboral usado es el de **America/Argentina/Buenos_Aires** (no UTC del servidor).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CLAUDE-CHAT** | Chat de Claude donde se muestran tablas/dashboard armados por el asistente. |
| **API-MCP-TOOLS** | Tools Streamable HTTP: `ping`, `whoami`, `list_sites`, `who_is_active_now`, `team_board_today`, `hours_summary`, `attendance_report_data`. |

## Entidades de dominio

`Usuario`, `Empresa`, `Sede`, `AsignacionSede`, `Fichada`, `Turno`, `SesiónMCP`

---

## Pasos trascendentes (camino feliz — horas de una sede)

1. El usuario **pide** en **UI-CLAUDE-CHAT** un resumen de horas de una **Sede** (ej. REX, últimos 10–14 días).
2. Claude **llama** `list_sites` o resuelve `factory_name=REX` vía tool.
3. Claude **llama** `hours_summary` y/o `attendance_report_data` con `from_date` / `to_date`.
4. El **Conector MCP** **resuelve** rol (owner/supervisor) y **invoca** la API SiCheck (`/attendance/reports/hours-preview`, etc.) con el JWT de la sesión.
5. El **Conector MCP** **devuelve** JSON slim (totales N / 50% / 100%, por empleado; detalle diario si el período es corto o hay empleado).
6. Claude **arma** el dashboard/tabla en el chat.

### Variante — quién está activo / tablero

1. Claude **llama** `who_is_active_now` o `team_board_today` (`day` opcional).
2. El **Conector MCP** **usa** el día Argentina y los endpoints de tablero (`/attendance/supervisor/today` o team-board).
3. Claude **lista** presentes, tardes, ausentes, jornadas abiertas.

### Variante — healthcheck

1. Claude **llama** `ping` (sin auth).
2. El **Conector MCP** responde `ok` + lista de tools publicadas.

---

## Caminos alternativos y excepciones

### EX-01 — Sesión inválida (401)

1. Access/refresh inválidos o store vacía.
2. El **Conector MCP** responde 401 OAuth → el usuario **repite** `CU-MCP-001`.

### EX-02 — Sede no encontrada

1. `factory_name` no matchea ninguna sede visible.
2. El **Conector MCP** **devuelve** error con la lista de sedes disponibles.

### EX-03 — Catálogo de tools incompleto en Claude

1. Claude solo “ve” un subconjunto (cache de conector / chat viejo).
2. El operador **desconecta/reconecta** el conector y **abre** chat nuevo. El servidor **siempre** publica las 7 tools en `tools/list`.

### EX-04 — Día UTC vs Argentina

1. Consultas “hoy” sin TZ Argentina mostraban vacíos a la noche (UTC ya en el día siguiente).
2. Mitigado: tablero/activos usan día laboral `America/Argentina/Buenos_Aires` (REQ-FUN-083).

---

## Tools MCP (contrato)

| Tool | Auth | Equiv. funcional SiCheck |
|------|------|---------------------------|
| `ping` | no | Health del conector |
| `whoami` | sí | Usuario de la sesión |
| `list_sites` | sí | Sedes visibles owner/supervisor |
| `who_is_active_now` | sí | Jornadas abiertas (subset tablero) |
| `team_board_today` | sí | `CU-SUP-001` (lectura) |
| `hours_summary` | sí | `CU-SUP-005` resumen |
| `attendance_report_data` | sí | Datos de reporte JSON (no PDF; `CU-SUP-002` parcial) |

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-MCP-010 | Misma visibilidad de sedes que en la web (owner: empresas; supervisor: asignadas). |
| RN-MCP-011 | Horas usan la misma preview de liquidación (normal / 50% / 100%) que SiCheck. |
| RN-MCP-012 | “Hoy” = calendario Argentina, no UTC del host. |
| RN-MCP-013 | Owner sin sede: puede recorrer hasta ~30 sedes (demo); preferir `factory_name`. |
| RN-MCP-014 | No sustituye export PDF/CSV de SiCheck; entrega JSON para que Claude presente. |

## Relaciones

| Relación | CU |
|----------|-----|
| **<<precedes>>** | `CU-MCP-001` |
| Reutiliza lectura de | `CU-SUP-001`, `CU-SUP-005` (y datos de `CU-SUP-002` sin archivo) |
| **<<include>>** implícito | sesión MCP / auth bearer |

## Trazabilidad

REQ-FUN-081, 083 · API-MCP-TOOLS · `mcp/src/mcpApp.ts`, `mcp/src/sicheck.ts` · API `/attendance/supervisor/today`, `/attendance/reports/hours-preview`, `/management/companies|factories`
