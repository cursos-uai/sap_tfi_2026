# CU-CFG-005 — Asignar sedes y turnos

## Nombre

**Asignar sedes y turnos a empleados**

## Objetivo

El **Dueño** **vincula** un **Legajo** a una **Sede** (**AsignacionSede**) y opcionalmente asigna **Turno** con vigencia (**AsignaciónTurno**).

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Configura asignaciones. |
| **Sistema SiCheck** | Persiste **AsignacionSede** y **AsignaciónTurno**. |

## Disparador

El caso de uso comienza cuando el **Dueño** elige un **Legajo** y presiona **Asignar sede / turno**.

## Pre-condición

- **Legajo** y **Sede** existen en la misma **Empresa**.
- **Turno** definido en **Contrato** del empleado.

## Post-condición

- Empleado puede fichar en **Sede** asignada.
- **Turno** aplicable para cálculo de asistencia.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-EMPLEADOS** | Sección asignaciones sede/turno en ficha del empleado. |

## Entidades de dominio

`Legajo`, `Sede`, `AsignacionSede`, `Turno`, `AsignaciónTurno`, `Contrato`

---

## Pasos trascendentes

1. El Dueño **abre** ficha de empleado en **UI-CFG-EMPLEADOS**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Dueño **selecciona** **Sede** a asignar.
4. El Dueño **opcionalmente** selecciona **Turno** y fecha `vigenteDesde`.
5. El Dueño **guarda**.
6. El Sistema **crea** **AsignacionSede**.
7. El Sistema **crea** **AsignaciónTurno** si corresponde.

---

## Excepciones

### EX-01 — Turno de otro contrato

1. El Sistema **rechaza** **Turno** no perteneciente al **Contrato** del **Legajo**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-CFG-040 | Sin **AsignacionSede** activa no hay fichada en esa **Sede**. |

## Trazabilidad

REQ-FUN-015, REQ-FUN-016 · UI-CFG-EMPLEADOS · D-ROB-CFG-005 ⏳
