# CU-SUP-005 — Consultar horas / pre-liquidación

## Nombre

**Consultar horas del equipo y cerrar pre-liquidación** (normal / extra 50% / extra 100% · política del Contrato · export)

## Objetivo

El **Supervisor** o **Dueño** **consulta** las horas trabajadas de su equipo en un período, con desglose de liquidación: **normal**, **extra 50%** y **extra 100%**, según la política del **Contrato** (refrigerio / tope / redondeo). Desde la misma pantalla puede pasar a **Anomalías** (`CU-SUP-006`) o a **Pre-liq**, y opcionalmente **cierra**, **revisa** y **exporta** una **PreLiquidacion** (snapshot CSV base o con plantilla).

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Consulta horas de empleados bajo su supervisión. |
| **Dueño** | Consulta horas de una **Empresa** propia. |
| **Sistema SiCheck** | Agrega **Fichada**/jornadas, aplica turnos y política del **Contrato**. |

## Disparador

El caso de uso comienza cuando el **Supervisor** o **Dueño** abre la solapa **Horas** del equipo.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol supervisor u owner.
- Período válido (fecha desde ≤ hasta; máx. 62 días).
- Dueño: **Empresa** seleccionada. Supervisor: alcance por **SupervisorAsignacion**.

## Post-condición

- **UI-SUP-HORAS** (solapa **Horas**) muestra totales por empleado (normal / 50% / 100% / trabajado).
- Opcionalmente se muestra **detalle diario** al expandir un empleado.
- Opcionalmente, desde el detalle, el actor **edita** entrada/salida (**<<extend>>** `CU-SUP-006`) y el Sistema **recalcula** las reglas de liquidación.
- Opcionalmente se **cierra** una **PreLiquidacion** (snapshot congelado) y se **exporta** CSV (Adapter) o **con plantilla** de Exportar.
- Consultar / cerrar snapshot **no** muta fichadas por sí solo; la mutación de fichadas es vía corrección (`CU-SUP-006`).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-SUP-HORAS** | Pantalla **Fichadas** con solapas **Horas / Anomalías / Pre-liq**. Solapa Horas: filtros período/sede/empleado, tabla totales, expansión detalle diario, **Editar** entrada/salida. Solapa Pre-liq: cerrar/revisar/anular/exportar (CSV o plantilla). |

## Entidades de dominio

`Empresa`, `Contrato`, `Sede`, `Usuario`, `AsignacionSede`, `Turno`, `Fichada`, `Jornada`, `PreLiquidacion`, `PreLiquidacionLinea`  
(Conceptos de liquidación: política en **Contrato**; normal / 50% / 100%; refrigerio; tope extras; estados draft/reviewed/exported.)  

**Diagrama de dominio (CORE):** [`d_dom_sup_005_consultar_horas_equipo.puml`](../../diagrams/plantuml/d_dom_sup_005_consultar_horas_equipo.puml) — solo nombres + relaciones →

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-SUP-HORAS** (solapa **Horas**).
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Supervisor **elige** período (y opcionalmente **Sede** / empleado).
4. El Sistema **obtiene** empleados en alcance y sus **Fichada** del período.
5. El Sistema **resuelve** **Turno** por día / **AsignacionSede**.
6. El Sistema **carga** política de liquidación del **Contrato** (extras / refrigerio / tope / redondeo).
7. El Sistema **calcula** por jornada: minutos normales, 50% y 100% (luego refrigerio y tope).
8. El Sistema **agrega** totales por empleado y **muestra** la tabla en la solapa **Horas**.
9. (Opcional) El Supervisor **expande** un empleado; el Sistema **muestra** el detalle diario.
10. (Opcional) El Supervisor **Edita** entrada y/o salida de un día → **<<extend>>** `CU-SUP-006` (Command + motivo); el Sistema **recalcula** y refresca totales/detalle.
11. (Opcional) El Supervisor **cierra pre-liquidación** (solapa **Pre-liq**): el Sistema **persiste** totales por empleado (`PreLiquidacion` + líneas) en estado `draft`.
12. (Opcional) El Supervisor **marca revisado** → estado `reviewed`.
13. (Opcional) El Supervisor **exporta** vía Adapter CSV **o** export-with-template → archivo descargable y estado `exported`.

---

## Caminos alternativos

### FA-01 — Período inválido

1. El Sistema **detecta** `hasta < desde` o período > 62 días.
2. El Sistema **muestra** error y **no calcula**.

### FA-02 — Sin fichadas en el período

1. El Sistema **retorna** lista vacía o totales en cero.
2. El Sistema **informa** que no hay datos.

### FA-03 — Sin permiso sobre sede/empresa

1. El Sistema **rechaza** 403.
2. El Sistema **no expone** datos de otros equipos.

### FA-04 — Export sin revisar

1. El actor intenta exportar un borrador.
2. El Sistema **rechaza** (400): debe pasar por `reviewed` antes.

### FA-05 — Adapter Libro de Sueldos Digital (ARCA) no integrado

1. El actor pide exporter `libro_sueldos_digital` / `arca` (Libro de Sueldos Digital hacia ARCA).
2. El Sistema responde **501** (stub); el CSV sigue disponible.

### FA-06 — Corrección desde detalle (<<extend>> SUP-006)

1. Motivo inválido / salida ≤ entrada / sin permiso → mismos errores que `CU-SUP-006`.
2. Tras éxito, la solapa **Horas** muestra totales recalculados.

### FA-07 — Sesión inválida o expirada (include CU-AUTH-001)

1. El Sistema **ejecuta** `CU-AUTH-001`.
2. El Sistema **detecta** token inválido o ausente.
3. El Sistema **redirige** al Supervisor a **UI-LOGIN**.
4. El Sistema **no calcula** horas ni modifica la **PreLiquidacion**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-014 | La política de liquidación vive en el **Contrato** (turno/empleado). Al crear un contrato se usan defaults de sistema y luego se editan en el contrato. |
| RN-015 | Al **cerrar**, los totales quedan **congelados** en el snapshot (`draft` → `reviewed` → `exported`; anular solo en borrador). |
| RN-017 | Extra 50%: tiempo trabajado **después del fin de turno** (día hábil), según política. |
| RN-018 | Extra 100%: **domingo** y/o **feriado**; **sábado** con el recargo (50% o 100%) que el **Contrato** le asigne (por defecto, sin recargo propio). Todos según `%` configurados en el **Contrato**. |
| RN-019 | Los minutos de liquidación se **redondean** al intervalo configurado en la empresa. |
| RN-020 | Jornadas abiertas (sin check-out) no inventan cierre para liquidar. |
| RN-021 | El listado puede pedirse en modo **summary** (solo totales) y el detalle diario bajo demanda. |
| RN-022 | **Refrigerio**: minutos no remunerados por jornada completa; se descuentan de normal → 50% → 100%. |
| RN-023 | **Tope diario de extras**: limita la suma de 50% + 100%; el excedente pasa a **normal**. |
| RN-024 | La UI de Fichadas agrupa **Horas / Anomalías / Pre-liq**; Anomalías es frontera de `CU-SUP-006`. |
| RN-025 | Export con plantilla aplica `ExportTemplate` sobre el **snapshot** (no sobre fichadas vivas). |

## Relaciones

> **include = Validar…** · **extend = menú**. Satélites: [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md) · `D-CU-CORE-001`.

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001, CU-SUP-010, CU-SUP-014, CU-SUP-015, CU-SUP-016 |
| **<<extend>>** | CU-SUP-006, CU-SUP-017, CU-SUP-018, CU-SUP-019, CU-SUP-025 |
| Relacionado (UI) | CU-SUP-001 — “Ir al tablero” es navegación de pantalla, no `<<extend>>` inverso (el tablero sí extiende hacia Horas) |

---

## Trazabilidad

| Artefacto | ID |
|-----------|-----|
| REQ | REQ-FUN-046, REQ-FUN-047, REQ-FUN-048 · (corrección) REQ-FUN-084 |
| UI | UI-SUP-HORAS (+ solapa Anomalías → UI-SUP-INCONSISTENCIAS) |
| CORE | Sí — ver [00_core_tp.md](../00_core_tp.md) |
| ROB / SEC / CLA / PAT | D-ROB-SUP-005 · D-SEC-SUP-005 · D-CLA-SUP-005 · D-PAT-SUP-005 (Adapter export; horas = política parametrizable) |
| Código | `HoursPreview.js`, `GET /attendance/reports/hours-preview`, `overtime_rules.py`, `pre_liquidations.py`, `payroll_export.py`, `POST .../export-with-template` |
| Patrón | [d_pat_sup_005_adapter_export.md](../05_cdr/d_pat_sup_005_adapter_export.md) |
