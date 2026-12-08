# D-ROB-SUP-001 — Análisis de robustez (PDR)

> **CU:** [CU-SUP-001](../03_casos_uso/cu_sup_001_ver_tablero_dia.md)  
> **Diagrama:** [`d_rob_sup_001_ver_tablero_dia.puml`](../../diagrams/plantuml/d_rob_sup_001_ver_tablero_dia.puml)  
> **CORE:** sí

**Criterio oral (profe):** frontera = pantallas prototipo · control = verbos CU · entity = DOM (D-DOM-SUP-001)

## Objetos

### Boundaries — pantallas prototipo

| ID | Rol |
|----|-----|
| **UI-SUP-TABLERO** | Tablero del día |
| **UI-LOGIN** | Sesión inválida |

### Controls — verbos del CU

| Control | Función |
|---------|---------|
| **ValidarSesion** | CU-AUTH-001 |
| **ListarSedesSupervision** | Sedes en alcance |
| **ConstruirTableroDia** | Consulta fichadas / turnos / jornada |
| **CalcularEstadoAsistencia** | Strategy Estandar \| Nocturno |

### Entities — DOM SUP-001

Usuario · SupervisorAsignacion · AsignacionSede · Sede · Fichada · **AsignacionTurno** · Turno · **Jornada** · **EstadoAsistencia**

Estado (código EN): `present` · `late` · `early_exit` · `absent` · `scheduled` · `no_shift`.

## Caminos alternativos (en rojo en el diagrama)

| ID (CU) | Condición | Camino en rojo en el diagrama | Objeto propio |
|---------|-----------|-------------------------------|---------------|
| FA-01 | Turno nocturno | ConstruirTableroDia → CalcularEstadoAsistencia (variante Strategy Nocturno) | No |
| FA-02 | Sin empleados asignados | ConstruirTableroDia → UI-SUP-TABLERO (tabla vacía con mensaje) | No |
| FA-03 | Sin permiso / fuera de alcance | ConstruirTableroDia → UI-SUP-TABLERO (error o listado vacío) | No |
| FA-04 | Sin sede / sede inválida | UI-SUP-TABLERO — ListarSedesSupervision (exige sede válida) | No |
| FA-05 | Sesión inválida o expirada (include CU-AUTH-001) | UI-LOGIN (objeto) + Supervisor—UI-LOGIN—ValidarSesion | Sí |

> Rojo = camino alternativo; la etiqueta de cada conexión roja lleva el ID del CU. Cuando varios FA comparten el mismo par de objetos, la etiqueta los lista juntos (`FA-xx · FA-yy`). Para los rechazos HTTP (400/403/501) el CU no nombra pantalla: la conexión va hacia la pantalla del caso de uso (supuesto de modelado).
> Los controles de validación satélite (`CU-SUP-010 Validar alcance de supervisión · CU-SUP-011 Validar sede y fecha del tablero`) no están como objeto en este diagrama; el rechazo se representa con la conexión roja del control principal.

## Checklist

- [x] Boundaries = prototipo
- [x] Controls = verbos CU
- [x] Entities = DOM SUP-001 completo
- [x] Caminos alternativos en rojo (un camino por cada FA/EX del CU)

## Siguiente

→ [D-SEC-SUP-001](../05_cdr/d_sec_sup_001_ver_tablero_dia.md)
