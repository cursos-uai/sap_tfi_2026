# TEST-SUP-006 — Revisar inconsistencias / corregir fichadas (caja blanca)

| Campo | Valor |
|-------|-------|
| CU | CU-SUP-006 |
| REQ | REQ-FUN-084 · 085 · 086 |
| ROB controls | Clasificar anomalía · Validar corrección · Semáforo · IA (parseo) |
| Código | `punch_inconsistencies`, `SetCheckoutCommand` / `AdjustPunchCommand`, `employee_anomaly_history`, `anomaly_ai` · UI Anomalías + Editar en Horas |
| Criterio | **Cobertura de ramas** |
| Suite | `test_punch_inconsistencies.py`, `test_punch_corrections.py`, `test_employee_anomaly_history.py`, `test_anomaly_ai.py` |

## Grafo (resumen)

```
classify_open_session(work_date, age)
  ├─ work_date < today → missing_checkout
  ├─ age ≥ 12h (hoy) → long_open
  └─ else → None

set_checkout(out ≤ in) → ValueError

level_for_score(s)
  ├─ s ≤ 39 → green
  ├─ s ≤ 74 → yellow
  └─ else → red

prepare_document_for_ai(pdf thin) → render PNG (vision)
```

<!-- CFG:start -->
## Grafo de flujo de control (criterio: ramas)

Los grafos de las unidades de este CU se generan desde el código (ver [todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1.

| Grafo | Unidad | V(G) | Ramas cubiertas |
|-------|--------|:----:|:---------------:|
| Anomalías por recorrido de fichadas (concurrent_open / orphan_checkout) | `punch_inconsistencies.py` | 8 | 13/13 |
| Anomalías por sesión (missing_checkout / long_open / late / early) | `punch_inconsistencies.py` | 12 | 21/21 |
| Clasificación de una sesión abierta | `punch_inconsistencies.py` | 3 | 4/4 |

**Anomalías por recorrido de fichadas (concurrent_open / orphan_checkout)**

![CFG sup006a](../../diagrams/cfg/cfg_sup006a.svg)

**Anomalías por sesión (missing_checkout / long_open / late / early)**

![CFG sup006b](../../diagrams/cfg/cfg_sup006b.svg)

**Clasificación de una sesión abierta**

![CFG sup006c](../../diagrams/cfg/cfg_sup006c.svg)

<!-- CFG:end -->

## Casos

| ID | Entrada | Esperado |
|----|---------|----------|
| INC-01 | día pasado abierto | missing_checkout |
| INC-02 | hoy ≥ 12 h abierto | long_open |
| INC-03 | hoy 2 h abierto | None |
| INC-04 | entrada previa fuera del período + nueva entrada | sin `concurrent_open` |
| INC-05 | salida huérfana fuera del período | se ignora |
| INC-06 | entrada fuera del período | se ignora |
| INC-07 | hoy 2 h abierto (en el recorrido completo) | sin anomalía |
| INC-08 | sesión cerrada sin turnos ni zona horaria | no se evalúa late/early |
| INC-09 | sesión cerrada sin turno ese día | no se evalúa late/early |
| INC-10 | sesión cerrada dentro de horario | sin anomalía |
| INC-11 | entrada puntual y salida temprana | solo `early_checkout` |
| INC-12 | turno nocturno | sin `early_checkout` |
| COR-01 | out antes de in | ValueError |
| HIS-01 | score 40 | yellow |
| HIS-02 | eventos missing+late | score &gt; 0, by_kind ok |
| AI-01 | JSON OpenAI fenced | parse ok |
| AI-02 | PDF thin (PDF EJEMPLO) | document_image_b64 PNG |

## Evidencia

```bash
pytest tests/test_punch_inconsistencies.py \
       tests/test_punch_corrections.py \
       tests/test_employee_anomaly_history.py \
       tests/test_anomaly_ai.py
```
