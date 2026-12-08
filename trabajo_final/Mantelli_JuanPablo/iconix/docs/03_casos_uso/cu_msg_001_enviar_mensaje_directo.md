# CU-MSG-001 — Enviar mensaje directo

## Nombre

**Enviar mensaje directo por sede**

## Objetivo

Usuarios autorizados **intercambian** **MensajeDirecto** en el contexto de una **Sede** (empleado↔supervisor, empleado↔dueño, etc.).

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado**, **Supervisor**, **Dueño** | Remitente/destinatario según permisos. |
| **Sistema SiCheck** | Valida par autorizado y persiste mensaje. |

## Disparador

El caso de uso comienza cuando el usuario elige un destinatario en una **Sede** y presiona **Enviar**.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Par remitente-destinatario **autorizado** en la **Sede** (RN-007).

## Post-condición

- **MensajeDirecto** persistido con timestamp.
- Destinatario puede marcar como leído.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-MSG** | Lista conversaciones, campo texto, enviar. |

## Entidades de dominio

`MensajeDirecto`, `Usuario`, `Sede`, `SupervisorAsignacion`

---

## Pasos trascendentes

1. El remitente **abre** **UI-MSG**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Sistema **lista** contactos permitidos en la **Sede**.
4. El remitente **selecciona** destinatario.
5. El remitente **escribe** contenido y **presiona** Enviar.
6. El Sistema **valida** autorización del par (RN-007).
7. El Sistema **crea** **MensajeDirecto**.
8. El Sistema **muestra** mensaje en hilo de conversación.

---

## Excepciones

### EX-01 — Par no autorizado

1. El Sistema **rechaza** HTTP 403.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-007 | Mensajes solo entre pares permitidos por rol y **SupervisorAsignacion**. |

## Trazabilidad

REQ-FUN-050, REQ-FUN-052 · UI-MSG · D-ROB-MSG-001 ⏳
