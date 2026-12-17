# TEST-SUP-001 — Ver tablero del día (caja blanca)

| Campo | Valor |
|-------|-------|
| CU | CU-SUP-001 |
| REQ | REQ-FUN-040, 031, 033 |
| ROB / PAT | CalculadorEstadoAsistencia (Strategy literal) |
| Código | `app/services/attendance_status.py` — `EstrategiaEstado`, `EstadoVsTurnoEstandar`, `EstadoTurnoNocturno`, `select_estrategia_estado` |
| Criterio | **Cobertura de ramas** + selección de strategy |
| Suite | `backend/tests/test_attendance_status.py` |

## Grafo (resumen)

```
resolve_day_completion
  ├─ !in → none
  ├─ out → complete
  ├─ day >= today → in_progress
  └─ else → incomplete

select_estrategia_estado(shift)
  ├─ overnight → EstadoTurnoNocturno
  └─ else → EstadoVsTurnoEstandar

resolve_attendance_status → strategy.calcular
  ├─ !shift → present | no_shift
  ├─ !in → absent (pasado) | scheduled (futuro/gracia) | absent (hoy post-gracia)
  ├─ Estandar + out temprano (≥30 min) → early_exit
  ├─ Nocturno + out temprano → present (no early_exit)
  ├─ is_late → late
  └─ else → present
```

<!-- CFG:start -->
## Grafo de flujo de control (criterio: ramas)

Los grafos de las unidades de este CU se generan desde el código (ver [todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1.

| Grafo | Unidad | V(G) | Ramas cubiertas |
|-------|--------|:----:|:---------------:|
| Estado de asistencia del día (Strategy) | `attendance_status.py` | 11 | 20/20 |
| Estado de completitud de la jornada | `attendance_status.py` | 4 | 6/6 |

**Estado de asistencia del día (Strategy)**

![CFG sup001a](../../diagrams/cfg/cfg_sup001a.svg)

**Estado de completitud de la jornada**

![CFG sup001b](../../diagrams/cfg/cfg_sup001b.svg)

<!-- CFG:end -->

## Casos

| ID | Escenario | Esperado |
|----|-----------|----------|
| ST-01 | sin entrada | completion=none |
| ST-02 | in+out | complete |
| ST-03 | in sin out hoy | in_progress |
| ST-04 | in sin out día pasado | incomplete |
| ST-05 | sin turno | no_shift |
| ST-06 | pasado sin in | absent |
| ST-07 | futuro sin in | scheduled |
| ST-08 | late / present | late / present |
| ST-09 | salida temprana diurno | early_exit |
| ST-10 | gracia frontera | is_late True/False |
| ST-11 | select diurno/nocturno | Estandar / Nocturno |
| ST-12 | misma salida temprano nocturno | present (no early_exit) |
| ST-13 | sin turno pero con check-in | present |
| ST-14 | hoy sin check-in, dentro de la gracia | scheduled |
| ST-15 | hoy sin check-in, gracia vencida | absent |
| ST-16 | salida 10 min antes del fin (< umbral de 30) | present (no early_exit) |
| ST-17 | salida justo 30 min antes (umbral inclusivo) | early_exit |
| ST-18 | utilidades: fecha naive, minutos tarde con segundos sueltos, completitud desde fichadas | None / 1 min / none-complete-in_progress |

## Evidencia

`evidence/pytest_last_run.txt`
