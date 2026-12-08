# CU-SUP-006 — Revisar inconsistencias y corregir fichadas

## Nombre

**Revisar inconsistencias de fichada y aplicar corrección (in/out) con auditoría**

## Objetivo

El **Supervisor** o **Dueño** **detecta** anomalías de fichada en un período (entrada sin salida, jornada abierta prolongada, etc.) y **corrige** la jornada (carga salida administrativa o ajusta horario), dejando **auditoría**. Opcionalmente prioriza con **OpenAI** (score + lectura de documento de novedad) y acumula **historial / semáforo** del empleado a partir de las correcciones. La corrección se inicia desde la solapa **Anomalías** o desde el **detalle diario** de **Horas** (`CU-SUP-005`).

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Revisa y corrige empleados bajo su supervisión. |
| **Dueño** | Revisa y corrige empleados de su **Empresa**. |
| **Sistema SiCheck** | Clasifica inconsistencias, ejecuta **Command** de corrección, persiste auditoría/historial; capa opcional OpenAI. |

## Disparador

El caso de uso comienza cuando el **Supervisor** o **Dueño** abre **Anomalías** (o elige **Editar día** desde **Horas**).

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol supervisor u owner.
- Período válido (≤ 62 días).
- Permiso sobre sede/empleado (misma regla que force check-out).
- (Opcional IA) El servicio de IA está habilitado en el servidor (clave configurada).

## Post-condición

- Lista de inconsistencias en **UI-SUP-INCONSISTENCIAS** (solapa **Anomalías**), con indicador de **novedad/documento** del día si existe (`CU-NOV-*`).
- Tras corrección: **Fichada** creada/ajustada + **CorreccionFichada** (incluye el tipo de anomalía, la fecha de trabajo y la severidad, para el historial).
- Semáforo del empleado actualizado (ventana 90 días, solo eventos corregidos).
- Las horas posteriores (`CU-SUP-005`) reflejan la jornada corregida.
- (Opcional) Análisis con IA: puntaje y explicación; **no** modifica fichadas.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-SUP-INCONSISTENCIAS** | Solapa **Anomalías**: filtros; tabla (sev., IA, Doc, detalle); chip historial; botón **Analizar con IA** (+ tilde *Solo doc*); overlay SiCheck IA; diálogo corregir (horario + motivo + doc si hay). |
| **UI-SUP-HORAS** | Solapa **Horas**: **Editar** entrada/salida (mismo Command + motivo). |

## Entidades de dominio

`Usuario`, `Sede`, `AsignacionSede`, `Contrato`, `Fichada`, **CorreccionFichada**, **Novedad** (documento del día; no altera fichadas)  

**Diagrama de dominio (CORE):** [`d_dom_sup_006_revisar_inconsistencias.puml`](../../diagrams/plantuml/d_dom_sup_006_revisar_inconsistencias.puml) — solo nombres + relaciones →

---

## Capas del detector

| Capa | Qué hace | ¿Mutación? |
|------|----------|------------|
| **A — Reglas** | Clasifica anomalías al abrir la solapa (cálculo en vivo sobre fichadas). | No |
| **B — Severidad** | Severidad de 1 a 100, heurística, para ordenar. | No |
| **C — IA (opc.)** | Análisis con IA: puntaje, etiqueta y justificación; puede **leer** PDF/imagen de novedad; opción *Solo doc*. | No (solo sugiere) |
| **D — Historial / semáforo** | Al **corregir**, anota el tipo de anomalía en la CorreccionFichada; score 0–100% últimos **90 días** (🟢🟡🔴). | Sí (auditoría) |

Las anomalías **abiertas** no suman al semáforo hasta que se corrigen.

---

## Tipos de anomalía (capa A)

| Código | Cuándo |
|--------|--------|
| `missing_checkout` | Día **pasado** con entrada y sin salida. |
| `long_open` | Día **hoy** con jornada abierta ≥ **12 h**. |
| `concurrent_open` | Nueva **entrada** con jornada anterior aún abierta. |
| `orphan_checkout` | **Salida** sin entrada previa emparejable. |
| `late_checkin` | Entrada después de inicio de turno + gracia. |
| `early_checkout` | Salida ≥ 30 min antes del fin de turno (no overnight). |

---

## Semáforo historial (capa D)

| Score (ventana 90 d) | Color |
|----------------------|-------|
| 0–39 % | Verde |
| 40–74 % | Amarillo |
| 75–100 % | Rojo |

- Se alimenta **solo** con correcciones que traen el tipo de anomalía.
- Los registros **no se borran**; fuera de 90 días dejan de sumar al %.
- Puntos por tipo (base): concurrente 35 · long_open 30 · sin salida 25 · huérfana 20 · tarde/temprano 10 (mezcla leve con severity al corregir).

---

## Pasos trascendentes (camino feliz)

### A — Desde Anomalías

1. El Supervisor **abre** **UI-SUP-INCONSISTENCIAS**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Supervisor **elige** período y filtros.
4. El Sistema **clasifica** anomalías (capa A+B), **cruza** novedades del día y **adjunta** semáforo historial.
5. El Sistema **muestra** tabla + panel historial (empleados con eventos).
6. *(Opcional)* El Supervisor **Analizar con IA** (todas o *Solo doc*) → overlay → capa C (lee documento si hay).
7. El Supervisor **elige** fila → ve doc si existe → **confirma** corrección (horario + motivo ≥ 5).
8. El Sistema **aplica** la corrección (salida manual o ajuste de horario) registrando el tipo de anomalía.
9. El Sistema **persiste** Fichada + CorreccionFichada (historial) y **refresca** lista/semáforo.

### B — Desde detalle de Horas (`<<extend>>` desde CU-SUP-005)

1. En **Horas**, **Edita** un día con fichada (`CU-SUP-006` extiende a `CU-SUP-005`).
2. Confirma con motivo ≥ 5.
3. Mismo Command + auditoría; recalcula N/50%/100%.

---

## Caminos alternativos

### FA-01 — Sin permiso
403 · no muta.

### FA-02 — Motivo inválido
400 · motivo &lt; 5 caracteres.

### FA-03 — Salida ≤ entrada
400 · no crea check-out / no ajusta fuera de orden.

### FA-04 — Jornada ya cerrada
400 · no duplica la salida.

### FA-05 — IA no configurada / error OpenAI
503/502 · lista por reglas sigue disponible; no muta.

### FA-06 — Documento placeholder / ilegible
IA declara que **no parece** certificado válido; no baja urgencia solo por el motivo declarado.

### FA-07 — *Solo doc* sin filas con novedad
UI informa; no llama a OpenAI.

### FA-08 — Sesión inválida o expirada (include CU-AUTH-001)
`CU-AUTH-001` detecta token inválido o ausente; el Sistema redirige al Supervisor a **UI-LOGIN**; no lista anomalías ni corrige fichadas.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-026 | `missing_checkout`: día **pasado** con entrada y sin salida. |
| RN-027 | `long_open`: día **hoy** con jornada abierta ≥ 12 h. |
| RN-028 | Corrección exige motivo auditado (≥ 5 caracteres). |
| RN-029 | La salida manual crea una fichada `check_out` con origen «corrección del supervisor». |
| RN-030 | El ajuste de horario cambia la hora de una fichada existente. |
| RN-031 | No altera GPS/FACE; canal administrativo (ver también RN-009). |
| RN-032 | Tras corregir, `CU-SUP-005` muestra horas recalculadas. |
| RN-033 | Anomalías se **calculan en vivo**; no hay tabla de “anomalía abierta”. |
| RN-034 | El historial/semáforo se alimenta al **corregir** (tipo de anomalía en la CorreccionFichada). |
| RN-035 | OpenAI **no corrige** ni aprueba novedades; solo sugiere. |
| RN-036 | Indicador Doc en Anomalías cruza **Novedad** (empleado+sede+día); ver `CU-NOV-001/002`. |
| RN-037 | Relacionado: `CU-SUP-004` cierra “ahora”; este CU permite horario explícito + listado + edición desde Horas. |

## Relaciones

> **include = Validar…** · **extend = menú**. Satélites: [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md) · `D-CU-CORE-001`.

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001, CU-SUP-010, CU-SUP-014, CU-SUP-021, CU-SUP-022 |
| **<<extend>>** | CU-SUP-023, CU-SUP-024, CU-SUP-025, CU-NOV-002, CU-MSG-001 |
| Extiende | CU-SUP-005 (menú Editar / solapa Anomalías); el tablero (`CU-SUP-001`) extiende **hacia** este CU — un solo sentido |
| Relacionado (UI) | “Ir al tablero” / “volver a Horas” es navegación de pantalla, no `<<extend>>` inverso (mismo criterio que SUP-005) |
| Relacionado | CU-SUP-004, CU-NOV-001 (documento del día), CU-SUP-005 (preview de horas tras corregir) |

## Trazabilidad

REQ-FUN-084 · REQ-FUN-085 · REQ-FUN-086 · UI-SUP-INCONSISTENCIAS · UI-SUP-HORAS · CORE · D-ROB/SEC/CLA/PAT-SUP-006 · TEST-SUP-006  

Código: `punch_inconsistencies.py`, `punch_corrections.py`, `employee_anomaly_history.py`, `anomaly_ai.py`, `routers/punch_corrections.py`, `Inconsistencias.js`, `HoursPreview.js` · migración `021_punch_correction_anomaly_history.sql`
