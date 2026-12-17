# D-CLA-SUP-005 — Diagrama de clases (CDR)

> **CU:** [CU-SUP-005](../03_casos_uso/cu_sup_005_consultar_horas_equipo.md) · **Deriva de:** [D-SEC-SUP-005](./d_sec_sup_005_consultar_horas_equipo.md)  
> **Diagrama:** [`d_cla_sup_005_consultar_horas_equipo.puml`](../../diagrams/plantuml/d_cla_sup_005_consultar_horas_equipo.puml)

**Attrs privados (-) + ops públicas (+).** Parnas: [nota](./07_nota_parnas_ocultamiento.md). Mismos objetos que ROB/SEC: `UI-SUP-HORAS` · `UI-LOGIN` · ValidarSesion · ConsultarHorasEquipo · CalcularHorasLiquidacion · CerrarPreLiquidacion · MarcarPreLiquidacionRevisada · ExportarPreLiquidacion · DOM SUP-005 (Empresa · Jornada · PreLiquidacion · PreLiquidacionLinea).  
<<extend>> Editar → SUP-006 · Adapter export → [D-PAT-SUP-005](./d_pat_sup_005_adapter_export.md).

**Firmas:** cada operación se escribe `operación(parámetros) : retorno`. Los parámetros se copian de los mensajes del D-SEC (en la SEC van los valores reales; en la CLA, el nombre formal, p. ej. `tieneRol(employee)` → `tieneRol(rol)`). El retorno sale de las flechas de retorno de la SEC; `void` si la operación no devuelve nada.

## Módulo de cada clase

> **Módulo = archivo del código donde está implementada la clase** (rutas relativas a `backend/app` o `frontend/src`). En las `<<entity>>` se agrega también el nombre de la clase en el código. Un control que orquesta un pedido figura en su router; una pieza reutilizable (estrategia, command, servicio) figura en su servicio.

| Clase | Estereotipo | Módulo | Clase en el código |
|-------|-------------|--------|--------------------|
| **UI-SUP-HORAS** | boundary | `components/HoursPreview.js` | — |
| **UI-LOGIN** | boundary | `components/Login.js` | — |
| **ValidarSesion** | control | `auth.py` | — |
| **ConsultarHorasEquipo** | control | `routers/attendance.py` | — |
| **CalcularHorasLiquidacion** | control | `services/overtime_rules.py` | — |
| **CerrarPreLiquidacion** | control | `routers/pre_liquidations.py` | — |
| **MarcarPreLiquidacionRevisada** | control | `routers/pre_liquidations.py` | — |
| **ExportarPreLiquidacion** | control | `routers/pre_liquidations.py` | — |
| **Empresa** | entity | `models.py` | `Company` |
| **Contrato** | entity | `models.py` | `Contract` |
| **Usuario** | entity | `models.py` | `User` |
| **Sede** | entity | `models.py` | `Factory` |
| **AsignacionSede** | entity | `models.py` | `FactoryEmployee` |
| **Turno** | entity | `models.py` | `Shift` |
| **Fichada** | entity | `models.py` | `TimePunch` |
| **Jornada** | entity | `schemas.py` | `PunchSessionOut` (derivada de `TimePunch`) |
| **PreLiquidacion** | entity | `models.py` | `PreLiquidation` |
| **PreLiquidacionLinea** | entity | `models.py` | `PreLiquidationLine` |

## Ocultamiento (Parnas)

| Clase | Secreto / decisión oculta | Interfaz visible |
|-------|---------------------------|------------------|
| CalcularHorasLiquidacion | redondeo / topes / % | `+ clasificar(...)` |
| ExportarPreLiquidacion | formato CSV/ARCA | `+ exportar(formato)` |
| PreLiquidacion | snapshot JSON / estados | attrs `- estado/- totalesJson` + ops de ciclo |
