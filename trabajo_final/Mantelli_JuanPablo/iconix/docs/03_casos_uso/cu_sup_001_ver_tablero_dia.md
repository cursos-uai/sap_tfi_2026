# CU-SUP-001 — Ver tablero del día

## Nombre

**Ver tablero de asistencia del día**

## Objetivo

El **Supervisor** (o **Dueño**) **visualiza** el estado de asistencia de su equipo en una **Sede** y fecha, comparando **Fichada** vs **Turno** asignado.

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Consulta tablero de empleados asignados. |
| **Dueño** | Misma vista sobre sus empresas. |
| **Sistema SiCheck** | Resuelve turnos y calcula **EstadoAsistencia**. |

## Disparador

El caso de uso comienza cuando el **Supervisor** (o **Dueño**) abre el **Tablero del día**.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol supervisor u owner.
- **SupervisorAsignacion** activa (supervisor) o propiedad de **Empresa** (dueño).

## Post-condición

- **UI-SUP-TABLERO** muestra filas: empleado, estado jornada, estado vs turno.
- No se modifican **Fichada** ni asignaciones.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-SUP-TABLERO** | Tabla empleados, filtros sede/fecha, badges de estado. |

## Entidades de dominio

`SupervisorAsignacion`, `AsignacionSede`, `Sede`, `Fichada`, `Turno`, `AsignaciónTurno`, `EstadoAsistencia`, `Jornada`  

**Diagrama de dominio (CORE):** [`d_dom_sup_001_ver_tablero_dia.puml`](../../diagrams/plantuml/d_dom_sup_001_ver_tablero_dia.puml) — solo nombres + relaciones →

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-SUP-TABLERO**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Supervisor **selecciona** **Sede** y fecha.
4. El Sistema **consulta** empleados supervisados en esa **Sede**.
5. El Sistema **obtiene** **Fichada** del día por **AsignacionSede**.
6. El Sistema **resuelve** **Turno** y **AsignaciónTurno** vigente por empleado.
7. El Sistema **elige** el criterio de estado según el turno (estándar o nocturno) y **calcula** estado (`present` · `late` · `early_exit` · `absent` · `scheduled` · `no_shift`).
8. El Sistema **calcula** completion de jornada (`none` · `complete` · `incomplete` · `in_progress`).
9. El Sistema **muestra** tabla en **UI-SUP-TABLERO**.

---

## Caminos alternativos

### FA-01 — Turno nocturno

1. El Sistema **aplica** el criterio de turno nocturno.
2. El Sistema **extiende** ventana de fichada al día siguiente para salida y **no** aplica `early_exit` diurno.
3. El Sistema **marca** salida (+1 día) cuando corresponde.

### FA-02 — Sin empleados asignados

1. El Sistema **consulta** alcance de supervisión / **AsignacionSede** para la **Sede** y fecha.
2. El Sistema **no encuentra** empleados bajo el Supervisor (o Dueño sin personal en esa sede).
3. El Sistema **muestra** tabla vacía con mensaje informativo en **UI-SUP-TABLERO**.
4. El Sistema **no calcula** estados ni completion.

### FA-03 — Sin permiso / fuera de alcance

1. El Sistema **ejecuta** `CU-AUTH-001` y **valida** alcance (`CU-SUP-010`).
2. El Supervisor **pide** una **Sede** (o empresa) fuera de su **SupervisorAsignacion**.
3. El Sistema **rechaza** o **filtra** esa sede: no muestra empleados ajenos.
4. El Sistema **muestra** error o listado vacío según el caso (sin filtrar datos de otro supervisor).

### FA-04 — Sin sede seleccionada / sede inválida

1. El Supervisor **abre** el tablero sin sede (o con sede inexistente).
2. El Sistema **exige** sede válida (`CU-SUP-011`) antes de armar filas.
3. El Sistema **no muestra** estados del día hasta que haya sede + fecha coherentes.

### FA-05 — Sesión inválida o expirada (include CU-AUTH-001)

1. El Sistema **ejecuta** `CU-AUTH-001`.
2. El Sistema **detecta** token inválido o ausente.
3. El Sistema **redirige** al Supervisor a **UI-LOGIN**.
4. El Sistema **no muestra** el tablero.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-006 | Supervisor solo ve empleados de su **SupervisorAsignacion**. |
| RN-004 | Turno resuelto por contrato, día y vigencia. |
| RN-005 | Tardanza = entrada después de inicio + gracia. |

---

## Relaciones

> **include = Validar…** · **extend = menú**. Satélites: [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md) · `D-CU-CORE-001`.

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001, CU-SUP-010, CU-SUP-011, CU-SUP-012, CU-SUP-013 |
| **<<extend>>** | CU-SUP-004, CU-SUP-002, CU-SUP-003, CU-SUP-005, CU-SUP-006 (+ CU-MSG-001 extra) |

## Trazabilidad

REQ-FUN-030–033, 040, 041, 044 · UI-SUP-TABLERO · D-ROB-SUP-001 ✅ · D-SEC-SUP-001 ✅ · D-CLA-SUP-001 ✅ · D-PAT-SUP-001 ✅ · TEST-SUP-001 ✅  
Código Strategy: `attendance_status.py`
