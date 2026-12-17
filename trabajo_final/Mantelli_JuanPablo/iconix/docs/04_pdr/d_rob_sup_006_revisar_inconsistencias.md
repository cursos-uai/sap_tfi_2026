# D-ROB-SUP-006 — Análisis de robustez (PDR)

> **CU:** [CU-SUP-006](../03_casos_uso/cu_sup_006_revisar_inconsistencias_corregir_fichadas.md)  
> **Diagrama:** [`d_rob_sup_006_revisar_inconsistencias.puml`](../../diagrams/plantuml/d_rob_sup_006_revisar_inconsistencias.puml)  
> **CORE:** sí

**Criterio oral (profe):** frontera = pantallas prototipo · control = verbos CU · entity = DOM (D-DOM-SUP-006)

## Objetos

### Boundaries — pantallas prototipo

| ID | Rol |
|----|-----|
| **UI-SUP-INCONSISTENCIAS** | Solapa **Anomalías** |
| **UI-SUP-HORAS** | **Editar** desde detalle Horas |
| **UI-LOGIN** | Sesión inválida |

### Controls — verbos del CU

| Control | Función |
|---------|---------|
| **ValidarSesion** | CU-AUTH-001 |
| **DetectarInconsistencias** | Reglas A + severity B; cruza Novedad |
| **CalcularSemaforoHistorial** | Score % 90 d desde CorreccionFichada |
| **EnriquecerAnomaliaIA** | OpenAI opc.; *Solo doc* |
| **AplicarCorreccionFichada** | Command set_checkout / adjust_punch |

### Entities — DOM SUP-006

Usuario · Sede · AsignacionSede · Contrato · Fichada · **CorreccionFichada** · **Novedad**  
(nombres DOM; en código: `CorreccionFichada` = `PunchCorrection`, `Novedad` = `DayNotice`)

## Caminos alternativos (en rojo en el diagrama)

| ID (CU) | Condición | Camino en rojo en el diagrama | Objeto propio |
|---------|-----------|-------------------------------|---------------|
| FA-01 | Sin permiso (403) | ValidarSesion → UI-SUP-INCONSISTENCIAS (rechazo) | No |
| FA-02 | Motivo inválido (400) | AplicarCorreccionFichada → UI-SUP-INCONSISTENCIAS y UI-SUP-HORAS (rechazo) | No |
| FA-03 | Salida ≤ entrada (400) | ídem FA-02 | No |
| FA-04 | Jornada ya cerrada (400) | ídem FA-02 | No |
| FA-05 | IA no configurada / error OpenAI | EnriquecerAnomaliaIA → UI-SUP-INCONSISTENCIAS (la lista por reglas sigue disponible) | No |
| FA-06 | Documento placeholder / ilegible | EnriquecerAnomaliaIA → UI-SUP-INCONSISTENCIAS (IA declara documento no válido) | No |
| FA-07 | Solo doc sin filas con novedad | DetectarInconsistencias → UI-SUP-INCONSISTENCIAS (la UI informa; no llama a OpenAI) | No |
| FA-08 | Sesión inválida o expirada (include CU-AUTH-001) | UI-LOGIN (objeto) + Supervisor—UI-LOGIN—ValidarSesion | Sí |

> Rojo = camino alternativo; la etiqueta de cada conexión roja lleva el ID del CU. Cuando varios FA comparten el mismo par de objetos, la etiqueta los lista juntos (`FA-xx · FA-yy`). Para los rechazos HTTP (400/403/501) el CU no nombra pantalla: la conexión va hacia la pantalla del caso de uso (supuesto de modelado).

## Checklist

- [x] Boundaries = prototipo
- [x] Controls = verbos CU
- [x] Entities = DOM SUP-006 (nombres de dominio)
- [x] Caminos alternativos en rojo (un camino por cada FA/EX del CU)

## Siguiente

→ [D-SEC-SUP-006](../05_cdr/d_sec_sup_006_revisar_inconsistencias.md)
