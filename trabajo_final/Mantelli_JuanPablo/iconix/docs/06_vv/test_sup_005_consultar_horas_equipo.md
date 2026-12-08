# TEST-SUP-005 — Consultar horas / pre-liquidación (caja blanca)

| Campo | Valor |
|-------|-------|
| CU | CU-SUP-005 |
| REQ | REQ-FUN-046, 047 |
| ROB / PAT | ExportadorPreliquidacion (Adapter) · horas = política parametrizable |
| Código | `app/services/overtime_rules.py` · `app/services/payroll_export.py` (Adapter) · `app/routers/pre_liquidations.py` (`review`, `export`) |
| Criterio | **Cobertura de ramas** |
| Suite | `backend/tests/test_overtime_rules.py` · `backend/tests/test_pre_liquidation_controls.py` |

## Grafo (resumen)

```
split_worked_minutes
  ├─ co < ci ∨ worked≤0 → (0,0,0)
  ├─ day_premium ∈ {50,100} → todo el día a ese bucket
  ├─ sin turno HH:MM → todo normal
  └─ else → within shift = normal; after_shift → 0|50|100 según policy
finalize_hour_buckets
  ├─ refrigerio → descuenta normal→50→100
  └─ tope extras → excedente OT pasa a normal
```

<!-- CFG:start -->
## Grafo de flujo de control (criterio: ramas)

Los grafos de las unidades de este CU se generan desde el código (ver [todos los grafos](cfg_grafos_flujo_control.md)). V(G) = decisiones + 1.

| Grafo | Unidad | V(G) | Ramas cubiertas |
|-------|--------|:----:|:---------------:|
| Reparto de minutos trabajados (normal / 50 % / 100 %) | `overtime_rules.py` | 10 | 16/16 |
| Refrigerio y tope diario de extras | `overtime_rules.py` | 4 | 6/6 |

**Reparto de minutos trabajados (normal / 50 % / 100 %)**

![CFG sup005a](../../diagrams/cfg/cfg_sup005a.svg)

**Refrigerio y tope diario de extras**

![CFG sup005b](../../diagrams/cfg/cfg_sup005b.svg)

<!-- CFG:end -->

## Casos

| ID | Escenario | Esperado |
|----|-----------|----------|
| HR-01 | Lun–vie dentro de turno | 100% normal |
| HR-02 | extras post fin (policy 50) | normal + ot50 |
| HR-03 | domingo (policy 100) | ot100 |
| HR-04 | feriado AR | ot100 |
| HR-05 | salida &lt; entrada | ceros |
| HR-06 | sin shift_start/end | todo normal |
| HR-07 | redondeo 15' | fronteras 7→0, 8→15, 22→15, 23→30 |
| HR-08 | normalize_pct inválido | default |
| HR-09 | refrigerio 60' | descuenta de normal primero |
| HR-10 | tope extras 60' | OT excedente → normal |
| HR-11 | finalize break+cap | orden refrigerio luego tope |
| HR-12 | entrada y salida en el mismo minuto | ceros |
| HR-13 | sábado con recargo 50 % | todo ot50 |
| HR-14 | turno nocturno 22–06 | el fin de turno es el día siguiente; solo lo posterior es extra |
| HR-15 | fichadas sin zona horaria (naive) | se toman como UTC |
| HR-16 | extras post turno con política 0 % / 100 % | normal / ot100 |
| HR-17 | horario de turno con formato inválido | todo normal |
| HR-18 | refrigerio 0 | sin descuento |
| HR-19 | tope 0 | sin tope |
| HR-20 | extras ≤ tope | sin recorte |
| HR-21 | política desde Contrato / Empresa (valores inválidos o fuera de rango) | normaliza a los defaults; el Contrato prevalece |
| HR-22 | paso de redondeo (válido, inválido, Contrato/Empresa) y redondeo por bucket | 15 por defecto; buckets redondeados |

## Controles de pre-liquidación (revisar / exportar)

```
review_pre_liquidation
  ├─ rol sin permiso / empresa ajena → 403 · id inexistente → 404
  ├─ estado ≠ draft → 400
  └─ draft → reviewed (registra quién y cuándo)
export_pre_liquidation / export_with_template
  ├─ rol sin permiso / empresa ajena → 403
  ├─ no revisada / anulada → 400
  ├─ formato desconocido → 400 (sin cambiar estado) · arca (stub) → 501 (no marca exportada)
  └─ csv / plantilla → entrega snapshot y marca exported (reexportar no pisa la auditoría)
get_payroll_exporter (Adapter)
  └─ alias csv/default/arca/afip · desconocido → ValueError
```

| ID | Escenario | Esperado |
|----|-----------|----------|
| PL-01 | Revisar un borrador | Pasa a `reviewed` y registra quién |
| PL-02 | Revisar un estado que no es borrador | 400 |
| PL-03 | Revisar/exportar con rol sin permiso o empresa ajena | 403 |
| PL-04 | Revisar un id inexistente | 404 |
| PL-05 | Exportar sin revisar o anulada | 400 |
| PL-06 | Exportar CSV de una revisada | Entrega el snapshot y marca `exported`; reexportar conserva la primera auditoría |
| PL-07 | Formato desconocido / ARCA (stub) | 400 sin cambiar estado / 501 sin marcar exportada |
| PL-08 | Exportar con plantilla | Respeta columnas; sin encabezado; bloquea borrador; plantilla inexistente 404; campo no permitido 400 |
| PL-09 | Adapter CSV sin líneas / valores faltantes | Solo encabezado / normaliza faltantes |
| PL-10 | `get_payroll_exporter` | Resuelve alias; desconocido lanza `ValueError` |

## Evidencia

`evidence/pytest_last_run.txt`
