# CORE del TP

> Solo estos CU se diseñan en profundidad (**CU → Dominio → ROB → SEC → CLA → PAT → TEST**).  
> El resto queda especificado en M1 (texto + diagrama general) sin CDR completo.

---

## Lista oficial (5 CORE)

| # | CU | Por qué es CORE | Cadena diseño |
|---|-----|-----------------|---------------|
| 1 | **CU-FIC-001** Registrar check-in | Corazón del producto (+ GPS/FACE/AUTH) | CU ✅ DOM ✅ ROB ✅ SEC ✅ CLA ✅ PAT ✅ (Adapter FACE + Chain) · TEST ✅ |
| 2 | **CU-FIC-002** Registrar check-out | Cierre de jornada (par simétrico) | CU ✅ DOM ✅ ROB ✅ SEC ✅ CLA ✅ PAT ✅ (Chain · showcase) · TEST ✅ |
| 3 | **CU-SUP-001** Ver tablero del día | Operación diaria del supervisor | CU ✅ DOM ✅ ROB ✅ SEC ✅ CLA ✅ PAT ✅ (Strategy estado) · TEST ✅ |
| 4 | **CU-SUP-005** Consultar horas / pre-liquidación | Política en **Contrato** · solapas Horas/Anomalías/Pre-liq · editar in/out (**<<extend>>** SUP-006) · snapshot export | CU ✅ DOM ✅ ROB ✅ SEC ✅ CLA ✅ PAT ✅ (Adapter export; horas = política parametrizable) · TEST ✅ |
| 5 | **CU-SUP-006** Revisar inconsistencias y corregir fichadas | Anomalías + Doc/IA opc. + semáforo historial · Command auditado · Editar desde Horas | CU ✅ DOM ✅ ROB ✅ SEC ✅ CLA ✅ PAT ✅ (Command) · TEST ✅ |

### Include / extend (criterio ≥5+5 por CORE)

- Convención: **`<<include>>` = Validar…** (obligatorio) · **`<<extend>>` = menú / flujo opcional**.
- Tablas + satélites FIC-01x / SUP-01x: [`03_casos_uso/cu_satelites_core_include_extend.md`](./03_casos_uso/cu_satelites_core_include_extend.md).
- Diagrama: `D-CU-CORE-001` → `diagrams/plantuml/d_cu_core_include_extend.puml` (overview sigue en `D-CU-GEN-001`).

### Includes clásicos de fichada (no son CORE aparte)

- `CU-AUTH-001`, `CU-GPS-001` — check-in **y** check-out
- `CU-FACE-001` — **solo check-in** (el check-out del empleado no exige facial)

### Explicitamente fuera de CORE (especificados + implementados, sin CDR completo)

AUTH-002/003, FIC-003, CFG-*, SUP-002/003/004, MSG-*, **NOV-001/002** (novedades/documentos del día; no alteran fichadas ni horas), **KIO-001/002** (canal tablet; misma jornada que FIC), **MCP-001/002** (conector Claude; solo lectura)

---

## Cadena mínima de trazabilidad (checklist)

```
REQ-FUN-023 → CU-FIC-001 → D-DOM-FIC-001 → UI-FIC-* → D-ROB-FIC-001 → D-SEC-FIC-001 → D-CLA-FIC-001 → D-PAT-FIC-001 → TEST-FIC-001 ✅
```

Las otras CORE:

```
REQ-FUN-024 → CU-FIC-002 → D-DOM-FIC-002 → UI-FIC-CHECKOUT → D-ROB-FIC-002 → D-SEC-FIC-002 → D-CLA-FIC-002 → D-PAT-FIC-002 → TEST-FIC-002 ✅
REQ-FUN-040 → CU-SUP-001 → D-DOM-SUP-001 → UI-SUP-TABLERO → D-ROB-SUP-001 → D-SEC-SUP-001 → D-CLA-SUP-001 → D-PAT-SUP-001 → TEST-SUP-001 ✅
REQ-FUN-046 → CU-SUP-005 → D-DOM-SUP-005 → UI-SUP-HORAS → D-ROB-SUP-005 → D-SEC-SUP-005 → D-CLA-SUP-005 → D-PAT-SUP-005 → TEST-SUP-005 ✅
REQ-FUN-084 → CU-SUP-006 → D-DOM-SUP-006 → UI-SUP-INCONSISTENCIAS → D-ROB-SUP-006 → D-SEC-SUP-006 → D-CLA-SUP-006 → D-PAT-SUP-006 → TEST-SUP-006 ✅
```

Docs: `docs/04_pdr/` · `docs/05_cdr/` · `docs/06_vv/` · diagramas PNG/SVG en `diagrams/plantuml/`.  
**Dominio (1 por CORE):** [`02_modelo_dominio/00_dominio_por_core.md`](./02_modelo_dominio/00_dominio_por_core.md) — solo nombres + flechas →.  
**Arquitectura (sistema):** [`07_arquitectura/d_arq_001_cliente_servidor_capas.md`](./07_arquitectura/d_arq_001_cliente_servidor_capas.md) — estilo Cristiá Cliente–Servidor de Tres Capas.

---

## Patrones por CORE

| CU | pattern (nombre TP) | based on |
|----|---------------------|----------|
| FIC-001 / FACE | AdaptadorIdentidadFacial + `build_checkin_chain()` | Adapter · Chain of Responsibility |
| FIC-002 | CadenaValidacionCheckOut (`build_checkout_chain` · Handlers) · showcase Chain | Chain of Responsibility |
| SUP-001 | CalculadorEstadoAsistencia (`EstrategiaEstado` · Estandar/Nocturno) | Strategy |
| SUP-005 | ExportadorPreliquidacion (`PayrollExportTarget`) | Adapter (CSV; Libro de Sueldos Digital / ARCA stub). Las horas N/50/100 son política parametrizable, no Strategy |
| SUP-006 | ComandoCorreccionFichada | Command |

---

## Capas de SUP-006 (no son CORE extra)

- **Reglas + `severity`:** priorización determinística (cálculo en vivo al abrir la solapa).
- **Novedad en la fila:** chip Doc + motivo; modal de corregir muestra/abre el archivo de la Novedad.
- **OpenAI (camino A):** **Analizar con IA** (+ tilde *Solo doc*) → `POST /attendance/inconsistencies/ai-enrich`. Lee PDF/imagen; si es placeholder → “no parece certificado”; **no corrige** ni aprueba.
- **Historial / semáforo:** al corregir se guarda `anomaly_kind` en `CorreccionFichada`; % últimos 90 días (🟢🟡🔴). Los registros no se borran; fuera de ventana no suman.
- El supervisor confirma corrección con motivo (Command). CORE es detectar + corregir + auditoría; IA/historial son capas del mismo CU.

## Idea en reserva (no CORE)

### Check-in por código de 4 dígitos (opción configurable del owner)

- **Idea:** el owner/admin configura el método de verificación de fichada (p. ej. solo facial · solo código · facial o código). El empleado check-in sigue yendo por **CU-FIC-001**; el código es variante de validación, no un CU de negocio aparte.
- **Cómo modelarlo si se retoma:** REQ + `CU-CFG-*` (política) fuera de CORE; FA / include en FIC-001; GPS/sede igual; auditoría “entrada por código”. Patrón posible: Strategy `EstrategiaVerificacionFichada` (Facial | Código) enganchado a FIC-001.
- **No es 5º CORE:** no abrir cadena ROB/SEC/CLA/PAT/TEST separada solo por el método de verificación.
- **Anotado:** 2026-11-05 · conversación seminario / ICONIX.
