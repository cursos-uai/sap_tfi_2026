# D-CLA-SUP-001 — Diagrama de clases (CDR)

> **CU:** [CU-SUP-001](../03_casos_uso/cu_sup_001_ver_tablero_dia.md) · **Deriva de:** [D-SEC-SUP-001](./d_sec_sup_001_ver_tablero_dia.md)  
> **Diagrama:** [`d_cla_sup_001_ver_tablero_dia.puml`](../../diagrams/plantuml/d_cla_sup_001_ver_tablero_dia.puml)

**Attrs privados (-) + ops públicas (+).** Parnas: [nota](./07_nota_parnas_ocultamiento.md). Mismos objetos que ROB/SEC: `UI-SUP-TABLERO` · `UI-LOGIN` · ValidarSesion · ListarSedesSupervision · ConstruirTableroDia · CalcularEstadoAsistencia · DOM SUP-001 (AsignacionTurno · Jornada · EstadoAsistencia).  
Strategy concretas → [D-PAT-SUP-001](./d_pat_sup_001_strategy_estado.md).

**Firmas:** cada operación se escribe `operación(parámetros) : retorno`. Los parámetros se copian de los mensajes del D-SEC (en la SEC van los valores reales; en la CLA, el nombre formal, p. ej. `tieneRol(employee)` → `tieneRol(rol)`). El retorno sale de las flechas de retorno de la SEC; `void` si la operación no devuelve nada.

## Módulo de cada clase

> **Módulo = archivo del código donde está implementada la clase** (rutas relativas a `backend/app` o `frontend/src`). En las `<<entity>>` se agrega también el nombre de la clase en el código. Un control que orquesta un pedido figura en su router; una pieza reutilizable (estrategia, command, servicio) figura en su servicio.

| Clase | Estereotipo | Módulo | Clase en el código |
|-------|-------------|--------|--------------------|
| **UI-SUP-TABLERO** | boundary | `components/SupervisorDashboard.js` | — |
| **UI-LOGIN** | boundary | `components/Login.js` | — |
| **ValidarSesion** | control | `auth.py` | — |
| **ListarSedesSupervision** | control | `routers/attendance.py` | — |
| **ConstruirTableroDia** | control | `routers/attendance.py` | — |
| **CalcularEstadoAsistencia** | control | `services/attendance_status.py` | — |
| **Usuario** | entity | `models.py` | `User` |
| **SupervisorAsignacion** | entity | `models.py` | `SupervisorAssignment` |
| **AsignacionSede** | entity | `models.py` | `FactoryEmployee` |
| **Sede** | entity | `models.py` | `Factory` |
| **Fichada** | entity | `models.py` | `TimePunch` |
| **AsignacionTurno** | entity | `models.py` | `EmployeeShift` |
| **Turno** | entity | `models.py` | `Shift` |
| **Jornada** | entity | `schemas.py` | `PunchSessionOut` (derivada de `TimePunch`) |
| **EstadoAsistencia** | entity | `services/attendance_status.py` | sin clase propia (valor calculado por `EstrategiaEstado`) |

## Ocultamiento (Parnas)

| Clase | Secreto / decisión oculta | Interfaz visible |
|-------|---------------------------|------------------|
| CalcularEstadoAsistencia | regla Strategy (medianoche) | `+ calcular(jornada, turno)` |
| Turno | persistencia turnos | attrs `- horaInicio/- horaFin/...` |
| EstadoAsistencia | mapeo interno de códigos | `+ producir(estado)` |
