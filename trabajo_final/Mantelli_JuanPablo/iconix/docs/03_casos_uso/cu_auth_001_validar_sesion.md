# CU-AUTH-001 — Validar sesión

## Nombre

**Validar sesión de usuario**

## Objetivo

El **Sistema SiCheck** verifica que el **Usuario** presente un token JWT válido antes de ejecutar una operación protegida.

## Actores

| Actor | Participación |
|-------|---------------|
| **Sistema SiCheck** | Ejecutor principal (sub-CU incluido por otros CU). |
| **Usuario** | Provee el token en cada solicitud autenticada. |

## Disparador

El caso de uso comienza cuando el cliente envía una solicitud a una operación protegida de la API (`Authorization: Bearer <token>`).

## Pre-condición

- El **Usuario** realizó previamente `CU-AUTH-002` y obtuvo un `access_token`.
- La solicitud HTTP incluye header `Authorization: Bearer <token>`.

## Post-condición

- El **Sistema SiCheck** identifica al **Usuario** (email, rol, nombre).
- La operación protegida puede continuar, o se rechaza si el token es inválido.

## Boundaries

| ID | Elemento |
|----|----------|
| — | Transversal; no tiene pantalla propia. Cada **Boundary** protegida invoca este CU al cargar. |

## Entidades de dominio

`Usuario`

---

## Pasos trascendentes (camino feliz)

1. El **Usuario** **envía** una solicitud a un endpoint protegido con el token JWT.
2. El Sistema **extrae** el token del header `Authorization`.
3. El Sistema **decodifica** y **valida** firma y expiración del token.
4. El Sistema **resuelve** el **Usuario** asociado al claim `sub` (email).
5. El Sistema **carga** rol y datos del **Usuario** en el contexto de la solicitud.
6. El Sistema **autoriza** la continuación del CU invocador.

---

## Caminos alternativos y excepciones

### EX-01 — Token ausente

1. El Sistema **detecta** que no hay header `Authorization`.
2. El Sistema **responde** HTTP 401 Unauthorized.
3. El Sistema **redirige** al flujo de **UI-LOGIN** en el cliente.

### EX-02 — Token expirado o inválido

1. El Sistema **falla** al decodificar o validar el token.
2. El Sistema **responde** HTTP 401 Unauthorized.
3. El CU invocador **no continúa**.

### EX-03 — Usuario inexistente

1. El Sistema **busca** el **Usuario** por email del token.
2. El Sistema **no encuentra** el registro.
3. El Sistema **responde** HTTP 401 Unauthorized.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-AUTH-001 | Todo endpoint de negocio requiere token válido salvo login/registro. |
| RN-AUTH-002 | El token incluye rol del **Usuario** para autorización posterior. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | Incluido por CU-FIC-001, CU-FIC-002, CU-SUP-001, CU-CFG-001, etc. |
| **<<precedes>>** | CU-AUTH-002 debe ejecutarse antes. |

## Trazabilidad

REQ-FUN-002 · D-ROB-AUTH-001 ⏳ · D-SEC-AUTH-001 ⏳
