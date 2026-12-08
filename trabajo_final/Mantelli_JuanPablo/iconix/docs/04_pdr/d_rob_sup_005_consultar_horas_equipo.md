# D-ROB-SUP-005 — Análisis de robustez (PDR)

> **CU:** [CU-SUP-005](../03_casos_uso/cu_sup_005_consultar_horas_equipo.md)  
> **Diagrama:** [`d_rob_sup_005_consultar_horas_equipo.puml`](../../diagrams/plantuml/d_rob_sup_005_consultar_horas_equipo.puml)  
> **CORE:** sí · **REQ:** FUN-046…048

**Criterio oral (profe):** frontera = pantallas prototipo · control = verbos CU · entity = DOM (D-DOM-SUP-005)

## Objetos

### Boundaries — pantallas prototipo

| ID | Rol |
|----|-----|
| **UI-SUP-HORAS** | Solapas **Horas** / **Pre-liq** (Editar → <<extend>> SUP-006) |
| **UI-LOGIN** | Sesión inválida |

### Controls — verbos del CU

| Control | Función |
|---------|---------|
| **ValidarSesion** | CU-AUTH-001 |
| **ConsultarHorasEquipo** | Preview totales / detalle |
| **CalcularHorasLiquidacion** | Política parametrizable (OvertimePolicy) N/50%/100%; no es Strategy |
| **CerrarPreLiquidacion** | Snapshot draft + líneas (paso 11 del CU) |
| **MarcarPreLiquidacionRevisada** | draft → reviewed (paso 12) |
| **ExportarPreLiquidacion** | reviewed → exported; descarga CSV / plantilla vía Adapter (paso 13). Ver [D-PAT-SUP-005](../05_cdr/d_pat_sup_005_adapter_export.md) |

### Entities — DOM SUP-005

**Empresa** · Contrato · Usuario · Sede · AsignacionSede · Turno · Fichada · **Jornada** · PreLiquidacion · **PreLiquidacionLinea**

## Caminos alternativos (en rojo en el diagrama)

| ID (CU) | Condición | Camino en rojo en el diagrama | Objeto propio |
|---------|-----------|-------------------------------|---------------|
| FA-01 | Período inválido | ConsultarHorasEquipo → UI-SUP-HORAS (error) | No |
| FA-02 | Sin fichadas en el período | ConsultarHorasEquipo → UI-SUP-HORAS (sin datos) | No |
| FA-03 | Sin permiso (403) | ConsultarHorasEquipo → UI-SUP-HORAS (error) | No |
| FA-04 | Export sin revisar (400) | ExportarPreLiquidacion → UI-SUP-HORAS (rechazo) | No |
| FA-05 | Adapter ARCA no integrado (501) | ExportarPreLiquidacion → UI-SUP-HORAS (rechazo) | No |
| FA-06 | Corrección desde detalle (<<extend>> SUP-006) | Nota roja «FA-06 · extend CU-SUP-006» (el flujo se dibuja en D-ROB-SUP-006) | No (extend) |
| FA-07 | Sesión inválida o expirada (include CU-AUTH-001) | UI-LOGIN (objeto) + Supervisor—UI-LOGIN—ValidarSesion | Sí |

> Rojo = camino alternativo; la etiqueta de cada conexión roja lleva el ID del CU. Cuando varios FA comparten el mismo par de objetos, la etiqueta los lista juntos (`FA-xx · FA-yy`). Para los rechazos HTTP (400/403/501) el CU no nombra pantalla: la conexión va hacia la pantalla del caso de uso (supuesto de modelado).

## Checklist

- [x] Boundaries = prototipo
- [x] Controls = verbos CU
- [x] Entities = DOM SUP-005 (sin CorreccionFichada — eso es SUP-006)
- [x] Caminos alternativos en rojo (un camino por cada FA/EX del CU)

## Siguiente

→ [D-SEC-SUP-005](../05_cdr/d_sec_sup_005_consultar_horas_equipo.md)
