# CU-MSG-002 — Enviar comunicado

## Nombre

**Enviar comunicado masivo por sede**

## Objetivo

El **Dueño** o **Supervisor** **difunde** un **MensajeDirecto** (o comunicado) a múltiples empleados de una **Sede** en una sola acción.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Broadcast a todos los empleados de sede. |
| **Supervisor** | Broadcast a empleados supervisados. |
| **Sistema SiCheck** | Envía hasta límite de destinatarios. |

## Disparador

El caso de uso comienza cuando el **Dueño** o **Supervisor** redacta un comunicado para una **Sede** y presiona **Enviar a todos**.

## Pre-condición

- Sesión válida; rol owner o supervisor.
- **Sede** seleccionada.

## Post-condición

- N **MensajeDirecto** creados (uno por destinatario) o registro de broadcast.
- Empleados ven comunicado en **UI-MSG**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-MSG-BROADCAST** | Formulario comunicado, sede, vista previa destinatarios. |

## Entidades de dominio

`MensajeDirecto`, `Sede`, `AsignacionSede`, `SupervisorAsignacion`

---

## Pasos trascendentes

1. El remitente **abre** **UI-MSG-BROADCAST**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El remitente **selecciona** **Sede** y **escribe** comunicado.
4. El remitente **presiona** Enviar comunicado.
5. El Sistema **resuelve** lista de destinatarios (equipo supervisado o todos en sede).
6. El Sistema **valida** límite máximo (ej. 200 destinatarios).
7. El Sistema **crea** **MensajeDirecto** por cada destinatario.
8. El Sistema **confirma** envío con cantidad de destinatarios.

---

## Excepciones

### EX-01 — Excede límite destinatarios

1. El Sistema **rechaza** o **trunca** según política.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-MSG-010 | Máximo 200 destinatarios por broadcast. |

## Trazabilidad

REQ-FUN-051 · UI-MSG-BROADCAST · D-ROB-MSG-002 ⏳
