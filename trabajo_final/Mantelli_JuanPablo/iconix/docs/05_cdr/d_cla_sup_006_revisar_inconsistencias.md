# D-CLA-SUP-006 — Diagrama de clases (CDR)

> **CU:** [CU-SUP-006](../03_casos_uso/cu_sup_006_revisar_inconsistencias_corregir_fichadas.md) · **Deriva de:** [D-SEC-SUP-006](./d_sec_sup_006_revisar_inconsistencias.md)  
> **Diagrama:** [`d_cla_sup_006_revisar_inconsistencias.puml`](../../diagrams/plantuml/d_cla_sup_006_revisar_inconsistencias.puml)

**Attrs privados (-) + ops públicas (+).** Parnas: [nota](./07_nota_parnas_ocultamiento.md). Mismos objetos que ROB/SEC: `UI-SUP-INCONSISTENCIAS` · `UI-SUP-HORAS` · `UI-LOGIN` · ValidarSesion · DetectarInconsistencias · CalcularSemaforoHistorial · EnriquecerAnomaliaIA · AplicarCorreccionFichada · DOM (CorreccionFichada · Novedad · …).  
Command concretas → [D-PAT-SUP-006](./d_pat_sup_006_comando_correccion_fichada.md).

**Firmas:** cada operación se escribe `operación(parámetros) : retorno`. Los parámetros se copian de los mensajes del D-SEC (en la SEC van los valores reales; en la CLA, el nombre formal, p. ej. `tieneRol(employee)` → `tieneRol(rol)`). El retorno sale de las flechas de retorno de la SEC; `void` si la operación no devuelve nada.

## Módulo de cada clase

> **Módulo = archivo del código donde está implementada la clase** (rutas relativas a `backend/app` o `frontend/src`). En las `<<entity>>` se agrega también el nombre de la clase en el código. Un control que orquesta un pedido figura en su router; una pieza reutilizable (estrategia, command, servicio) figura en su servicio.

| Clase | Estereotipo | Módulo | Clase en el código |
|-------|-------------|--------|--------------------|
| **UI-SUP-INCONSISTENCIAS** | boundary | `components/Inconsistencias.js` | — |
| **UI-SUP-HORAS** | boundary | `components/HoursPreview.js` | — |
| **UI-LOGIN** | boundary | `components/Login.js` | — |
| **ValidarSesion** | control | `auth.py` | — |
| **DetectarInconsistencias** | control | `routers/punch_corrections.py` | — |
| **CalcularSemaforoHistorial** | control | `services/employee_anomaly_history.py` | — |
| **EnriquecerAnomaliaIA** | control | `services/anomaly_ai.py` | — |
| **AplicarCorreccionFichada** | control | `services/punch_corrections.py` | — |
| **Usuario** | entity | `models.py` | `User` |
| **Sede** | entity | `models.py` | `Factory` |
| **AsignacionSede** | entity | `models.py` | `FactoryEmployee` |
| **Contrato** | entity | `models.py` | `Contract` |
| **Fichada** | entity | `models.py` | `TimePunch` |
| **CorreccionFichada** | entity | `models.py` | `PunchCorrection` |
| **Novedad** | entity | `models.py` | `DayNotice` |

## Ocultamiento (Parnas)

| Clase | Secreto / decisión oculta | Interfaz visible |
|-------|---------------------------|------------------|
| EnriquecerAnomaliaIA | proveedor IA / prompt | `+ enriquecer(...)` |
| AplicarCorreccionFichada | mutación + auditoría | `+ execute(accion)` |
| CorreccionFichada | tabla punch_corrections | attrs `- accion/- motivo/...` |
