# Matriz de trazabilidad REQ → CU

> **ICONIX Milestone 1:** cada requerimiento funcional debe traducirse en uno o más casos de uso.  
> Cadena completa del curso: `REQ → CU → UI → ROB → SEC → CLA → PAT → TEST`  
> Referencia: [Checklist del TP](https://cursos-uai.github.io/sap_tfi_2026/checklist.html)

**Estado:** CORE (FIC-001/002, SUP-001/005/006) con ROB/SEC/CLA/PAT ✅ · TEST ✅ (caja blanca en `docs/06_vv/`) — resto especificado sin CDR completo.  
**Lista CORE:** [`../00_core_tp.md`](../00_core_tp.md)

---

## Leyenda

| Símbolo | Significado |
|---------|-------------|
| ✅ | Enlace definido |
| ⏳ | Pendiente de especificar |
| — | No aplica |

---

## Trazabilidad

| REQ-FUN | Requerimiento (resumen) | CU asociado(s) | UI (prototipo) | ROB | SEC | CLA | TEST |
|---------|-------------------------|----------------|----------------|-----|-----|-----|------|
| REQ-FUN-001 | Login email/password | CU-AUTH-002 | UI-LOGIN | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-002 | Validar sesión | CU-AUTH-001 | — (transversal) | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-003 | Registrar dispositivo | CU-AUTH-002 | UI-LOGIN | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-004 | Cerrar sesión | CU-AUTH-003 | UI-PERFIL | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-010 | Administrar empresas | CU-CFG-001 | UI-CFG-EMPRESA | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-011 | Administrar sedes GPS | CU-CFG-002 | UI-CFG-SEDES | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-012 | Administrar contratos | CU-CFG-003 | UI-CFG-CONTRATOS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-013 | Definir turnos | CU-CFG-003 | UI-CFG-TURNOS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-014 | Alta empleados + código único | CU-CFG-004 | UI-CFG-EMPLEADOS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-015 | Asignar sedes | CU-CFG-005 | UI-CFG-EMPLEADOS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-016 | Asignar turnos | CU-CFG-005 | UI-CFG-EMPLEADOS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-017 | Asignar supervisores | CU-CFG-006 | UI-CFG-SUPERVISION | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-020 | Seleccionar sede | CU-FIC-001, CU-FIC-002 | UI-FIC-FICHADA | D-ROB-FIC-001/002 ✅ | D-SEC-FIC-001/002 ✅ | D-CLA-FIC-001/002 ✅ | ⏳ |
| REQ-FUN-021 | Obtener GPS | CU-GPS-001 | UI-FIC-FICHADA | (include FIC) | (include FIC) | (include FIC) | ⏳ |
| REQ-FUN-022 | Validar geocerca | CU-GPS-001 | UI-FIC-ERROR-RADIO | (include FIC) | (include FIC) | (include FIC) | ⏳ |
| REQ-FUN-023 | Check-in | CU-FIC-001 | UI-FIC-CHECKIN | D-ROB-FIC-001 ✅ | D-SEC-FIC-001 ✅ | D-CLA-FIC-001 ✅ | TEST-FIC-001 ✅ |
| REQ-FUN-024 | Check-out | CU-FIC-002 | UI-FIC-CHECKOUT | D-ROB-FIC-002 ✅ | D-SEC-FIC-002 ✅ | D-CLA-FIC-002 ✅ | TEST-FIC-002 ✅ |
| REQ-FUN-025 | Rechazar doble entrada (cualquier canal) | CU-FIC-001, CU-KIO-002 | UI-FIC-FICHADA, UI-KIO-FICHADA | D-ROB-FIC-001 ✅ | D-SEC-FIC-001 ✅ | D-CLA-FIC-001 ✅ | ⏳ |
| REQ-FUN-026 | Rechazar salida sin entrada | CU-FIC-002, CU-KIO-002 | UI-FIC-FICHADA | D-ROB-FIC-002 ✅ | D-SEC-FIC-002 ✅ | D-CLA-FIC-002 ✅ | ⏳ |
| REQ-FUN-027 | Persistir audit GPS + origen | CU-FIC-001, CU-FIC-002, CU-KIO-002 | — | D-ROB-FIC-001/002 ✅ | D-SEC-FIC-001/002 ✅ | D-CLA-FIC-001/002 ✅ | ⏳ |
| REQ-FUN-028 | Consultar jornada | CU-FIC-003 | UI-FIC-FICHADA | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-030 | Resolver turno | CU-SUP-001 | — | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-031 | Calcular estado | CU-SUP-001 | UI-SUP-TABLERO | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-032 | Turnos nocturnos | CU-SUP-001 | UI-SUP-TABLERO | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-033 | Minutos de gracia | CU-SUP-001 | — | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-040 | Tablero del día | CU-SUP-001 | UI-SUP-TABLERO | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | TEST-SUP-001 ✅ |
| REQ-FUN-041 | Columnas jornada/estado | CU-SUP-001 | UI-SUP-TABLERO | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-042 | Export PDF/CSV | CU-SUP-002 | UI-SUP-REPORTES | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-043 | Ver dispositivos | CU-SUP-003 | UI-SUP-DEVICES | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-044 | Dueño ve supervisión | CU-SUP-001, CU-SUP-002 | UI-SUP-* | D-ROB-SUP-001 ✅ | D-SEC-SUP-001 ✅ | D-CLA-SUP-001 ✅ | ⏳ |
| REQ-FUN-045 | Forzar check-out + auditoría | CU-SUP-004 | UI-SUP-FORCE-OUT | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-046 | Consultar horas equipo (N/50/100) | CU-SUP-005 | UI-SUP-HORAS | D-ROB-SUP-005 ✅ | D-SEC-SUP-005 ✅ | D-CLA-SUP-005 ✅ | TEST-SUP-005 ✅ |
| REQ-FUN-047 | Reglas extras + redondeo | CU-SUP-005 | UI-SUP-HORAS | D-ROB-SUP-005 ✅ | D-SEC-SUP-005 ✅ | D-CLA-SUP-005 ✅ | ⏳ |
| REQ-FUN-048 | Filtros sede/empleado + detalle | CU-SUP-005 | UI-SUP-HORAS | D-ROB-SUP-005 ✅ | D-SEC-SUP-005 ✅ | D-CLA-SUP-005 ✅ | ⏳ |
| REQ-FUN-050 | Mensaje directo | CU-MSG-001 | UI-MSG | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-051 | Comunicado masivo | CU-MSG-002 | UI-MSG-BROADCAST | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-052 | Marcar leído | CU-MSG-001 | UI-MSG | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-060 | Cargar novedad / documento del día | CU-NOV-001 | UI-NOV / UI-SUP-HORAS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-061 | Aprobar o rechazar novedad (sin mutar fichadas) | CU-NOV-002 | UI-NOV | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-062 | Indicador Doc/novedad en tablero · Horas · Anomalías | CU-NOV-001, CU-NOV-002, CU-SUP-001, CU-SUP-005, CU-SUP-006 | UI-SUP-* | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-063 | Descargar archivo de novedad | CU-NOV-001, CU-NOV-002 | UI-NOV | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-070 | Verify facial en check-in (móvil/kiosco) | CU-FACE-001, CU-FIC-001, CU-KIO-002 | UI-FIC-FACE | (include FIC/KIO) | (include FIC/KIO) | D-PAT-FIC-001 ✅ | ⏳ |
| REQ-FUN-071 | Enrol facial en primer login | CU-FACE-001, CU-AUTH-002 | UI-FIC-FACE | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-072 | Administrar dispositivos kiosco | CU-KIO-001 | UI-CFG-KIOSCO | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-073 | Fichar en kiosco (legajo+cara) | CU-KIO-002 | UI-KIO-FICHADA | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-075 | Sync UI móvil vs kiosco / rechazo | CU-FIC-001, CU-FIC-003, CU-KIO-002 | UI-FIC-FICHADA | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-080 | Autorizar conector Claude (OAuth) | CU-MCP-001 | UI-MCP-AUTH | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-081 | Consultar asistencia vía tools MCP | CU-MCP-002 | API-MCP-TOOLS / UI-CLAUDE-CHAT | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-082 | Tools siempre listadas + sesión/refresh persistente | CU-MCP-001, CU-MCP-002 | API-MCP-TOOLS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-083 | Día laboral Argentina en consultas MCP | CU-MCP-002 | API-MCP-TOOLS | ⏳ | ⏳ | ⏳ | ⏳ |
| REQ-FUN-084 | Inconsistencias + corregir fichadas (+ Doc en fila) | CU-SUP-006 | UI-SUP-INCONSISTENCIAS | D-ROB-SUP-006 ✅ | D-SEC-SUP-006 ✅ | D-CLA-SUP-006 ✅ | TEST-SUP-006 ✅ |
| REQ-FUN-085 | Semáforo / historial al corregir (90 d) | CU-SUP-006 | UI-SUP-INCONSISTENCIAS | (ext. ROB/SEC) | — | — | test_employee_anomaly_history ✅ |
| REQ-FUN-086 | Analizar con IA + revisar documento | CU-SUP-006 | UI-SUP-INCONSISTENCIAS | (ext. capa C) | — | — | test_anomaly_ai ✅ |

---

## Cadenas CORE (trazabilidad end-to-end)

```
REQ-FUN-023 → CU-FIC-001 → UI-FIC-* → D-ROB-FIC-001 → D-SEC-FIC-001 → D-CLA-FIC-001 → D-PAT-FIC-001 → TEST-FIC-001 ✅
REQ-FUN-024 → CU-FIC-002 → UI-FIC-CHECKOUT → D-ROB-FIC-002 → D-SEC-FIC-002 → D-CLA-FIC-002 → D-PAT-FIC-002 → TEST-FIC-002 ✅
REQ-FUN-040 → CU-SUP-001 → UI-SUP-TABLERO → D-ROB-SUP-001 → D-SEC-SUP-001 → D-CLA-SUP-001 → D-PAT-SUP-001 → TEST-SUP-001 ✅
REQ-FUN-046 → CU-SUP-005 → UI-SUP-HORAS → D-ROB-SUP-005 → D-SEC-SUP-005 → D-CLA-SUP-005 → D-PAT-SUP-005 → TEST-SUP-005 ✅
REQ-FUN-084 → CU-SUP-006 → UI-SUP-INCONSISTENCIAS → D-ROB-SUP-006 → D-SEC-SUP-006 → D-CLA-SUP-006 → D-PAT-SUP-006 → TEST-SUP-006 ✅
REQ-FUN-085 / 086 → misma cadena CU-SUP-006 (extensiones historial + IA; no abren CORE aparte)
```

Docs TEST: [`../06_vv/00_indice_vv.md`](../06_vv/00_indice_vv.md).

Includes en fichada móvil: `CU-AUTH-001`, `CU-GPS-001`, `CU-FACE-001` (verify).  
Kiosco (producto, sin CDR CORE): `CU-KIO-001`, `CU-KIO-002` (+ GPS/FACE verify).  
MCP (producto, sin CDR CORE): `CU-MCP-001`, `CU-MCP-002` (lectura sobre SUP-001/005).  
Novedades (producto, sin CDR CORE): `CU-NOV-001`, `CU-NOV-002` (Doc en tablero / Horas / Anomalías).

---

## Cobertura

| Métrica | Valor |
|---------|-------|
| REQ-FUN Must/Should | ~54 (incl. novedades 060…063 · facial/kiosco 070…075 · MCP 080…083 · anomalías 084…086) |
| REQ-FUN con CU asignado | todos los Must/Should listados |
| CU listados / especificados | 28 / 28 ✅ (incl. KIO + MCP + NOV + SUP-006) |
| CORE con ROB/SEC/CLA/PAT/TEST | **5 / 5** ✅ (FIC-001/002, SUP-001/005/006) · **165 pytest** |
