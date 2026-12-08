# D-PAT-SUP-005 — ExportadorPreliquidacion

> **CU:** [CU-SUP-005](../03_casos_uso/cu_sup_005_consultar_horas_equipo.md)  
> **Diagrama de roles:** [`d_pat_sup_005_adapter_export.puml`](../../diagrams/plantuml/d_pat_sup_005_adapter_export.puml)  
> **Secuencia del patrón:** [`d_pseq_sup_005_adapter_export.puml`](../../diagrams/plantuml/d_pseq_sup_005_adapter_export.puml)  
> **Estándar:** Cristiá (2015) · [índice patrones](./00_patrones_cristia.md)

El patrón de este CU es el **Adapter de exportación**. El cálculo de horas N/50/100 **no** se modela como patrón (ver la sección “Cálculo de horas”).

---

## Documentación del patrón (formato cátedra)

```
Pattern ExportadorPreliquidacion based on Adapter because

Cambios previstos: i) el formato hacia RRHH / sueldos puede cambiar
(CSV hoy; Libro de Sueldos Digital / ARCA mañana) sin alterar el
snapshot PreLiquidacion ni el CU de consulta y cierre; ii) pueden
existir varios Adapters concretos detrás del mismo Target.

Funcionalidad: exportar el snapshot congelado de una pre-liquidación a
bytes descargables.

Restricciones de diseño: el router de pre-liquidación no debe conocer
el layout del archivo ni la API de ARCA; solo conoce el Target
(PayrollExportTarget.export).

where
    Target                  is PayrollExportTarget (clase abstracta · services/payroll_export.py)
    Adapter                 is CsvPayrollExporter (producción)
    Adapter                 is ArcaPayrollExporter (stub: lanza NotImplementedError → HTTP 501)
    Adaptee                 is csv.DictWriter (biblioteca estándar de Python)
    Adaptee                 is Libro de Sueldos Digital / ARCA (futuro, no integrado)
    Client                  is ExportarPreLiquidacion (pre_liquidations.export_pre_liquidation · POST /pre-liquidations/{id}/export)
    Request()               is export(pre_liquidation_id, company_id, from_date, to_date, lines)

comments
La clase abstracta PayrollExportTarget declara export(...), que devuelve
(contenido, media_type, extensión). El selector get_payroll_exporter(name)
resuelve los alias (csv / default / arca / afip) y rechaza formatos
desconocidos; el Client no instancia ningún Adapter.

Hoy el Adaptee real es modesto (csv.DictWriter, que recibe diccionarios
y escribe filas): el beneficio principal del patrón es potencial y está en
ARCA, un formato externo que no controlamos. Estructuralmente este diseño
también es una familia de implementaciones de una misma interfaz con un
selector, es decir, se parece a un Strategy de formatos. Se eligió
Adapter porque el problema es traducir hacia un formato externo (ver
“Alternativas consideradas”).

POST /pre-liquidations/{id}/export-with-template usa
services/custom_export.py y no pasa por PayrollExportTarget: queda fuera
de este patrón.

Verificación de completitud (Gamma et al., Adapter): Target, Adapter(s),
Adaptee(s), Client y Request() están mapeados.
```

---

## Diagrama y código

| | |
|--|--|
| **Diagrama de roles** | [`d_pat_sup_005_adapter_export.svg`](../../diagrams/plantuml/d_pat_sup_005_adapter_export.svg) |
| **Secuencia del patrón** | [`d_pseq_sup_005_adapter_export.svg`](../../diagrams/plantuml/d_pseq_sup_005_adapter_export.svg) |
| **Código** | `backend/app/services/payroll_export.py` · `backend/app/routers/pre_liquidations.py` |
| **Tests** | `backend/tests/test_pre_liquidation_controls.py` (sección “Adapter payroll_export”) |
| **Alineado a** | [D-CLA-SUP-005](./d_cla_sup_005_consultar_horas_equipo.md) · [D-SEC-SUP-005](./d_sec_sup_005_consultar_horas_equipo.md) |

## Secuencia del patrón

![Secuencia del Adapter de exportación](../../diagrams/plantuml/d_pseq_sup_005_adapter_export.svg)

El Client pide el exportador al selector, llama a `export(...)` sobre el Target y recibe los bytes; si el formato es ARCA, el Adapter responde que no está integrado (HTTP 501) y el estado de la pre-liquidación no cambia.

## Cálculo de horas: política parametrizable (no es Strategy)

La liquidación N/50/100 la hacen dos pasos consecutivos de `services/overtime_rules.py`: `split_worked_minutes` parte los minutos del día y `finalize_hour_buckets` aplica refrigerio y tope diario de extras. Ambos se parametrizan con `OvertimePolicy`, que sale del Contrato (o de la Empresa si el Contrato no la define).

La variación entre contratos está en los **datos** (porcentajes, refrigerio, tope, redondeo), no en el **algoritmo**: no hay una familia de algoritmos intercambiables detrás de una interfaz común, y los dos pasos no son alternativas entre sí, sino etapas. Por eso este cálculo **no se documenta como Strategy**. Compárese con CU-SUP-001, donde `EstadoVsTurnoEstandar` y `EstadoTurnoNocturno` sí son dos algoritmos con la misma interfaz, elegidos en tiempo de ejecución.

Si en el futuro un convenio exigiera un algoritmo distinto y no solo otros números, ahí correspondería introducir una Strategy.

## Alternativas, beneficios y costos

### Alternativas consideradas

| Alternativa | Por qué no |
|-------------|------------|
| Armar el CSV dentro del router de pre-liquidación | Acopla el router al layout; cualquier formato nuevo lo modifica. |
| Strategy de formatos | Es una lectura válida (misma interfaz, varias implementaciones). Se prefirió Adapter porque el motivo del cambio es integrar un formato externo que no controlamos, no elegir entre algoritmos propios. |
| Implementar ya la integración con ARCA | Fuera de alcance del año 1; queda como stub documentado (501). |

### Beneficios

- El snapshot `PreLiquidacion` queda intacto; agregar ARCA es completar un Adapter.
- `get_payroll_exporter` resuelve alias (csv / default / arca / afip) y rechaza formatos desconocidos.
- Los adapters se prueban sin HTTP ni base (selector con alias, formato desconocido, adapter CSV).

### Costos

- Hoy hay un solo formato real: el beneficio de ARCA es potencial.
- Una capa extra para un uso simple.
- Hay que mantener los alias y el contrato `export(...)` estables.

## Trazabilidad

`CU-SUP-005` → D-ROB → D-SEC → D-CLA → **D-PAT-SUP-005** → `payroll_export.py`
