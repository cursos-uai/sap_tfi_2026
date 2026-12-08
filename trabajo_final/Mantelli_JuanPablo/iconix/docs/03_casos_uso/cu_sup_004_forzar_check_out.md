# CU-SUP-004 — Forzar check-out de empleado

## Nombre

**Forzar cierre de jornada (check-out) de un empleado**

## Objetivo

El **Supervisor** (o el **Dueño**) **cierra** la jornada abierta de un **Empleado** cuando este no puede o no registró la salida, registrando un **motivo** y dejando **auditoría**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Inicia el CU desde el tablero; solo sobre empleados de su `SupervisorAsignacion` en la sede. |
| **Dueño** | Puede iniciar el mismo CU sobre empleados de sedes de sus empresas. |
| **Sistema SiCheck** | Valida permisos, crea **Fichada** `check_out` y persiste auditoría. |
| **Empleado** | No interactúa; es el sujeto de la jornada cerrada. |

## Disparador

El caso de uso comienza cuando el **Supervisor** (o **Dueño**) elige una jornada abierta de un empleado y presiona **Forzar check-out**.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Actor con rol Supervisor o Dueño.
- Existe **Fichada** `check_in` abierta (sin `check_out` posterior) del empleado en la **Sede**.
- Supervisor: existe **SupervisorAsignacion** activa supervisor→empleado en esa sede.
- Dueño: es dueño de la **Empresa** de la sede.

## Post-condición

- Existe **Fichada** `check_out` con `source = supervisor_forced` (sin GPS ni facial).
- Existe registro de auditoría: forzador, empleado, sede, punches in/out, motivo, timestamp.
- El tablero muestra la jornada cerrada.

## Boundaries (GUI)

| ID | Elemento |
|----|----------|
| **UI-SUP-TABLERO** | Tablero del día / team-board (lista de empleados). |
| **UI-SUP-FORCE-OUT** | Diálogo: motivo obligatorio + confirmar cierre. |

## Entidades de dominio

`Usuario`, `AsignacionSede`, `SupervisorAsignacion`, `Sede`, `Fichada`, `AuditoríaCheckOutForzado`

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-SUP-TABLERO**.
2. El Sistema **ejecuta** `CU-AUTH-001` y **muestra** empleados con jornada en curso.
3. El Supervisor **elige** un empleado con entrada abierta y **presiona** *Cerrar jornada*.
4. El Sistema **muestra** **UI-SUP-FORCE-OUT**.
5. El Supervisor **ingresa** el motivo y **confirma**.
6. El Sistema **valida** permisos (asignación o dueño de sede).
7. El Sistema **verifica** que exista **Fichada** `check_in` abierta.
8. El Sistema **crea** **Fichada** `check_out` sin coordenadas (`source=supervisor_forced`).
9. El Sistema **persiste** la auditoría (forzador, empleado, sede, motivo, ids de punches).
10. El Sistema **actualiza** **UI-SUP-TABLERO** mostrando jornada cerrada.

---

## Caminos alternativos

### FA-01 — Sin permiso sobre el empleado

1. El Sistema **detecta** que el Supervisor no tiene **SupervisorAsignacion** (o el Dueño no es dueño de la sede).
2. El Sistema **responde** 403.
3. El Sistema **no crea** **Fichada** ni auditoría.

### FA-02 — Sin jornada abierta

1. El Sistema **detecta** que no hay `check_in` pendiente.
2. El Sistema **responde** 400 *"No hay jornada abierta para cerrar"*.
3. El Sistema **no crea** **Fichada**.

### FA-03 — Motivo inválido

1. El Sistema **rechaza** motivo vacío o menor a 5 caracteres.
2. El Sistema **no crea** **Fichada**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-SUP-040 | Check-out forzado **no** exige GPS ni verificación facial. |
| RN-SUP-041 | Todo check-out forzado exige motivo (≥ 5 caracteres) y registro de auditoría. |
| RN-SUP-042 | Supervisor solo fuerza check-out de empleados bajo su **SupervisorAsignacion** en la sede. |
| RN-SUP-043 | Dueño puede forzar check-out en sedes de sus empresas. |
| RN-SUP-044 | La **Fichada** forzada usa `source=supervisor_forced` para distinguirla del check-out móvil. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001 |
| **<<extend>>** / relacionado | CU-SUP-001 (se dispara desde el tablero) |
| Contrasta con | CU-FIC-002 (check-out del propio empleado con GPS) |

## Trazabilidad

REQ-FUN-045 (nuevo) · UI-SUP-TABLERO · UI-SUP-FORCE-OUT · D-ROB-SUP-004 ⏳ · TEST-SUP-004 ⏳
