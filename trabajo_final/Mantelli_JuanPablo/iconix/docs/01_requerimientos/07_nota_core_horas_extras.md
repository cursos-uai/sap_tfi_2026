# Nota — CORE: Horas del equipo / extras 50%–100%

> **Estado:** ✅ cerrado — REQ + CU + CDR hechos.  
> **Lista oficial:** [`../00_core_tp.md`](../00_core_tp.md)

---

## Qué funcionalidad

Vista **Fichadas** (`HoursPreview.js`) con solapas **Horas / Anomalías / Pre-liq**:

- **Horas:** período, sede, empleado · totales normal / 50% / 100% · refrigerio + tope · detalle por día · **Editar** entrada/salida (extend SUP-006 → recalcula)
- **Anomalías:** `CU-SUP-006` (listado + Doc + IA opc. + semáforo historial + corrección)
- **Pre-liq:** cierre snapshot `draft` → `reviewed` → export CSV (Adapter) o **con plantilla**; Libro de Sueldos Digital (ARCA) stub 501
- Código: `HoursPreview.js`, `Inconsistencias.js`, `attendance.hours_preview`, `overtime_rules.py`, `pre_liquidations`, `payroll_export`, `punch_corrections`

---

## Artefactos

| Artefacto | ID / archivo |
|-----------|----------------|
| REQ | FUN-046, FUN-047, FUN-048 · (corrección) FUN-084 · (historial/IA) FUN-085, FUN-086 |
| CU | [CU-SUP-005](../03_casos_uso/cu_sup_005_consultar_horas_equipo.md) · [CU-SUP-006](../03_casos_uso/cu_sup_006_revisar_inconsistencias_corregir_fichadas.md) |
| UI | `UI-SUP-HORAS` · `UI-SUP-INCONSISTENCIAS` |
| ROB | D-ROB-SUP-005 · D-ROB-SUP-006 |
| SEC | D-SEC-SUP-005 · D-SEC-SUP-006 |
| CLA | D-CLA-SUP-005 · D-CLA-SUP-006 |
| PAT | D-PAT-SUP-005 Adapter export (horas = política parametrizable) · D-PAT-SUP-006 Command |
| TEST | TEST-SUP-005 ✅ · TEST-SUP-006 ✅ |

---

## Lista CORE (oficial)

| # | CU | Estado diseño |
|---|-----|----------------|
| 1 | CU-FIC-001 Check-in (+ FACE/GPS/AUTH) | ROB/SEC/CLA + Adapter ✅ · TEST ✅ |
| 2 | CU-FIC-002 Check-out | ROB/SEC/CLA + Chain ✅ · TEST ✅ |
| 3 | CU-SUP-001 Tablero del día | ROB/SEC/CLA + Strategy ✅ · TEST ✅ |
| 4 | CU-SUP-005 Horas / pre-liquidación | ROB/SEC/CLA + Adapter export ✅ · TEST ✅ |
| 5 | CU-SUP-006 Inconsistencias / corrección (+ Doc/IA/historial) | ROB/SEC/CLA + Command ✅ · TEST ✅ |

---

## Ver también

- Política de liquidación en **contrato** (`overtime_*_pct`, refrigerio, tope, redondeo)  
- Nota estudio Adapter (FIC-001): [`../05_cdr/08_nota_estudio_patron_adapter.md`](../05_cdr/08_nota_estudio_patron_adapter.md)
- Adapter export sueldos (SUP-005): [`../05_cdr/d_pat_sup_005_adapter_export.md`](../05_cdr/d_pat_sup_005_adapter_export.md)
