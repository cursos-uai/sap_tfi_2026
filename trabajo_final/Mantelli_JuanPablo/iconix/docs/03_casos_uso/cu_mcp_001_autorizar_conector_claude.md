# CU-MCP-001 — Autorizar conector Claude

## Nombre

**Conectar Claude a SiCheck con credenciales owner/supervisor**

## Objetivo

El **Dueño** o **Supervisor** **autoriza** al **Asistente Claude** a consultar datos de asistencia en su nombre: Claude inicia OAuth contra el **Conector MCP**, el usuario ingresa email/contraseña SiCheck y el Sistema emite tokens de sesión (access + refresh) ligados al JWT SiCheck.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** / **Supervisor** | Ingresa credenciales en la pantalla de autorización. |
| **Asistente Claude** | Cliente MCP (claude.ai custom connector / Claude Code). Dispara OAuth al llamar una tool protegida. |
| **Sistema SiCheck** | Valida login (`CU-AUTH-002`) y expone API de consulta. |
| **Conector MCP** | Servidor Streamable HTTP (`mcp/`): OAuth DCR, pantalla Conectar SiCheck, sesiones. |

## Disparador

El caso de uso comienza cuando el **Dueño** o **Supervisor** agrega el conector SiCheck en Claude y Claude inicia el flujo OAuth.

## Pre-condición

- El **Conector MCP** está desplegado con `MCP_BASE_URL` HTTPS público apuntando a `/mcp`.
- La API SiCheck (`SICHECK_API_BASE_URL`) está accesible desde el conector.
- En Claude → Connectors, la URL del conector es exactamente `{MCP_BASE_URL}/mcp`.
- El usuario tiene rol `owner` o `supervisor`.

## Post-condición

- Existe **SesiónMCP** con `access_token`, `refresh_token` y `sicheck_token` asociados al **Usuario**.
- Claude puede invocar tools protegidas (`CU-MCP-002`) hasta que expire o se revoque el refresh.
- Empleados **no** pueden autorizar el conector.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-MCP-AUTH** | Pantalla HTML *Conectar SiCheck* (`GET /authorize`) — email, contraseña, botón Autorizar (con loading). |
| **UI-CLAUDE-CONNECTOR** | Claude.ai → Settings → Connectors (fuera de SiCheck; configuración del cliente). |

## Entidades de dominio

`Usuario`, `SesiónMCP`, `ClienteOAuth`, `Empresa`, `Sede`

---

## Pasos trascendentes (camino feliz)

1. El Dueño/Supervisor **configura** en **UI-CLAUDE-CONNECTOR** la URL `{MCP_BASE_URL}/mcp`.
2. El usuario **pide** a Claude un dato protegido (ej. *quién está activo en REX*).
3. Claude **invoca** una tool MCP protegida sin bearer → el **Conector MCP** responde **401** + `WWW-Authenticate` (resource metadata OAuth).
4. Claude **registra** cliente OAuth (`POST /register`, DCR) y **abre** autorización.
5. El **Conector MCP** **muestra** **UI-MCP-AUTH**.
6. El usuario **ingresa** email y contraseña y **presiona** *Autorizar* (el botón entra en loading).
7. El **Conector MCP** **autentica** contra SiCheck (`POST /auth/login`) y **verifica** rol owner/supervisor.
8. El **Conector MCP** **emite** código de autorización (PKCE) y **redirige** al callback de Claude.
9. Claude **intercambia** el código por access + refresh (`POST /token`).
10. El **Conector MCP** **persiste** **SesiónMCP** (disco `.data/oauth-store.json`) y Claude **reintenta** la tool (`CU-MCP-002`).

---

## Caminos alternativos y excepciones

### FA-01 — Refresh de access token

1. El access expira (TTL ~8 h).
2. Claude **usa** `refresh_token` (`grant_type=refresh_token`).
3. El **Conector MCP** **rota** tokens **aunque el access ya haya expirado** (el refresh no depende del access).
4. Claude **continúa** sin pedir login de nuevo (mientras el refresh sea válido ~30 d y la store exista).

### FA-02 — Bearer JWT SiCheck directo (Claude Code / demos)

1. El cliente envía `Authorization: Bearer <JWT SiCheck>`.
2. El **Conector MCP** **trata** el JWT como sesión (sin OAuth web).

### EX-01 — Rol empleado

1. El login SiCheck es OK pero el rol no es owner/supervisor.
2. El **Conector MCP** **rechaza** (403) en **UI-MCP-AUTH**.

### EX-02 — URL / tunnel incorrecto (404)

1. Claude apunta a un host ngrok viejo o ruta distinta de `/mcp`.
2. Toda llamada (incluido `ping`) responde **404**.
3. El operador **actualiza** la URL en **UI-CLAUDE-CONNECTOR** y **reconecta**.

### EX-03 — Reinicio del MCP sin persistencia (histórico)

1. Antes de la store en disco, reiniciar el MCP invalidaba sesiones en memoria → Claude veía 401 y tools “perdidas”.
2. Mitigado: persistencia + refresh correcto (REQ-FUN-082).

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-MCP-001 | Solo **owner** y **supervisor** autorizan el conector. |
| RN-MCP-002 | El conector es **solo lectura**; no crea fichadas ni cambia configuración. |
| RN-MCP-003 | Las tools se **listan siempre** (con o sin login); la auth se exige al **llamarlas**. |
| RN-MCP-004 | Access TTL corto; refresh largo; ambos persisten en disco del conector. |
| RN-MCP-005 | `MCP_BASE_URL` debe ser la URL pública actual (ngrok gratuito cambia al reiniciar). |

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | `CU-AUTH-002` (login SiCheck vía API) |
| **<<precedes>>** | `CU-MCP-002` |

## Trazabilidad

REQ-FUN-080, 082 · UI-MCP-AUTH · `mcp/src/oauth.ts`, `mcp/src/store.ts`, `mcp/src/index.ts` · endpoints `/authorize`, `/token`, `/register`, `/.well-known/*`
