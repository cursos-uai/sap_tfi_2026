# CU-AUTH-003 — Cerrar sesión

## Nombre

**Cerrar sesión**

## Objetivo

El **Usuario** **finaliza** su sesión local eliminando el token almacenado en el cliente.

## Actores

| Actor | Participación |
|-------|---------------|
| **Usuario** | Solicita cerrar sesión. |
| **Sistema SiCheck** | En v1 no invalida token server-side; el cliente descarta credenciales. |

## Disparador

El caso de uso comienza cuando el **Usuario** elige **Cerrar sesión** en la aplicación.

## Pre-condición

- El **Usuario** tiene sesión activa (token almacenado localmente).

## Post-condición

- El token JWT se **elimina** del almacenamiento local del navegador/PWA.
- **UI-LOGIN** queda disponible como pantalla inicial.
- Solicitudes posteriores **fallan** en `CU-AUTH-001` hasta nuevo login.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-PERFIL** | Opción **Cerrar sesión** en menú o perfil. |

## Entidades de dominio

`Usuario`

---

## Pasos trascendentes (camino feliz)

1. El **Usuario** **abre** **UI-PERFIL** (o menú de usuario).
2. El **Usuario** **presiona** **Cerrar sesión**.
3. El cliente **elimina** `access_token` y estado de usuario del storage.
4. El cliente **redirige** a **UI-LOGIN**.

---

## Caminos alternativos

### FA-01 — Sesión expirada antes del logout explícito

1. Una solicitud **falla** con HTTP 401 en `CU-AUTH-001`.
2. El cliente **elimina** token automáticamente.
3. El cliente **redirige** a **UI-LOGIN**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-AUTH-005 | Logout es principalmente del lado cliente (JWT stateless). |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<precedes>>** | Requiere CU-AUTH-002 previo. |

## Trazabilidad

REQ-FUN-004 · UI-PERFIL · D-ROB-AUTH-003 ⏳
