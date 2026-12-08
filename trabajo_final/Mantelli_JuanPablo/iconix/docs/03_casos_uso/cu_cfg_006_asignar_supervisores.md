# CU-CFG-006 — Asignar supervisores

## Nombre

**Asignar supervisores a empleados por sede**

## Objetivo

El **Dueño** **define** **SupervisorAsignacion** vinculando un **Usuario** supervisor con empleados en una **Sede**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Configura relaciones. |
| **Sistema SiCheck** | Persiste **SupervisorAsignacion**. |

## Disparador

El caso de uso comienza cuando el **Dueño** elige una **Sede** y presiona **Asignar supervisor**.

## Pre-condición

- **Usuario** supervisor con **AsignacionSede** en la **Sede**.
- Empleados con **AsignacionSede** en la misma **Sede**.

## Post-condición

- Supervisor ve empleados en **UI-SUP-TABLERO** y puede enviarles **MensajeDirecto**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-SUPERVISION** | Selector sede, supervisor, lista empleados asignados. |

## Entidades de dominio

`SupervisorAsignacion`, `Usuario`, `Sede`, `AsignacionSede`

---

## Pasos trascendentes

1. El Dueño **abre** **UI-CFG-SUPERVISION**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Dueño **selecciona** **Sede**.
4. El Dueño **selecciona** **Usuario** supervisor.
5. El Dueño **asigna** empleados del listado disponible.
6. El Dueño **guarda**.
7. El Sistema **crea** registros **SupervisorAsignacion**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-006 | Tablero y mensajes usan **SupervisorAsignacion**. |

## Trazabilidad

REQ-FUN-017 · UI-CFG-SUPERVISION · D-ROB-CFG-006 ⏳
