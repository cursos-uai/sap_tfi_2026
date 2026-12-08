# Modelo de dominio v0 — SiCheck

> **ICONIX:** El modelo de dominio es un glosario del proyecto. Debe elaborarse **antes** de escribir los casos de uso en detalle.  
> Versión inicial (~2 h). Se refinará en PDR/CDR al dibujar robustez y secuencia.

**Diagrama overview (M1):** [`d_dom_v0_modelo_dominio.puml`](../../diagrams/plantuml/d_dom_v0_modelo_dominio.puml)  

**Dominio por CU CORE** (criterio oral · solo nombres + flechas →): [`00_dominio_por_core.md`](./00_dominio_por_core.md)

---

## Glosario de conceptos

| Concepto | Definición |
|----------|------------|
| **Usuario** | Persona con credenciales de acceso y un rol (Dueño, Supervisor, Empleado). Puede tener foto enrolada para verificación facial. |
| **Empresa** | Organización cliente que contrata personal; agrupa sedes, contratos y legajos. |
| **Sede** | Lugar físico de prestación (planta, obra, taller) con coordenadas GPS y radio de geocerca. |
| **Contrato** | Régimen laboral que agrupa turnos y define la política de liquidación de horas (extras, refrigerio, tope, redondeo). Ej. "REX", "Taller". |
| **PreLiquidacion** | Snapshot congelado de horas de un período (borrador → revisado → exportado) listo para sueldos. |
| **PreLiquidacionLinea** | Línea de una PreLiquidacion: totales congelados de un empleado en el período (normal / 50% / 100%). |
| **Turno** | Horario recurrente por día de semana: inicio, fin y tolerancia para tardanza. |
| **Legajo** | Relación de empleo de un Usuario en una Empresa (código, puesto, contrato). |
| **AsignacionSede** | Vínculo de un empleado a una Sede donde puede fichar. |
| **AsignacionTurno** | Turno asignado a un empleado en una sede con vigencia temporal. |
| **SupervisorAsignacion** | Relación explícita supervisor → empleado por sede. |
| **Fichada** | Registro de evento check-in o check-out con timestamp, datos GPS (opcionales si el check-out fue forzado/corregido) y **origen** (`mobile`, `kiosk`, `supervisor_forced`, `supervisor_corrected`, …). |
| **CorreccionFichada** | Auditoría de corrección administrativa (`set_checkout` / `adjust_punch`) con `reason`; opcionalmente `anomaly_kind` / `work_date` / `severity_at_correction` / `novedad_id` para **historial-semáforo** del empleado (90 días). |
| **Novedad** | Documento por día (`target_date` + `reason` + archivo + `status` pending/approved/rejected). No altera fichadas ni liquidación; SUP-006 la cruza (Doc) y la IA puede leer el archivo. |
| **AuditoriaCheckOutForzado** | Registro de quién forzó el cierre de jornada, a quién, sede, motivo y punches asociados. |
| **Jornada** | Par entrada/salida de un empleado en una sede (puede estar en curso). Independiente del canal de fichada. |
| **EstadoAsistencia** | Evaluación vs turno (código EN): `present` · `late` · `early_exit` · `absent` · `scheduled` · `no_shift` — Strategy SUP-001. |
| **MensajeDirecto** | Comunicación entre usuarios autorizados en contexto de sede. |
| **DispositivoConfianza** | Registro de terminal/navegador usado en un login. |
| **DispositivoKiosco** | Tablet/terminal compartida vinculada a una **Sede** (código de emparejamiento, token de dispositivo, activo). |
---

## Relaciones principales (las del diagrama, flechas en un solo sentido)

```
Empresa ──► Sede · Contrato · Legajo · PreLiquidacion
Sede ──► DispositivoKiosco
Contrato ──► Turno
Legajo ──► Usuario · Contrato · AsignacionSede
AsignacionSede ──► Sede · AsignacionTurno · Fichada
AsignacionTurno ──► Turno
SupervisorAsignacion ──► Usuario (supervisor) · Usuario (empleado) · Sede
Jornada ──► Fichada · EstadoAsistencia
CorreccionFichada ──► Fichada · Novedad · Usuario (empleado) · Usuario (corregidoPor)
Novedad ──► Usuario (empleado) · Usuario (creadaPor) · Sede
AuditoriaCheckOutForzado ──► Fichada · Usuario (empleado) · Usuario (forzadoPor) · Sede
PreLiquidacion ──► PreLiquidacionLinea
PreLiquidacionLinea ──► Usuario (empleado)
MensajeDirecto ──► Usuario (remitente) · Usuario (destinatario) · Sede
DispositivoConfianza ──► Usuario
```

> Sin cardinalidades ni rombos (criterio de la cátedra: no son necesarios). El diagrama v0 usa el mismo estilo que los dominios por CU: solo nombres y flechas.

---

## Reglas de dominio (RN) — borrador

| ID | Regla |
|----|-------|
| RN-001 | Solo un Usuario con rol Empleado puede registrar Fichada (en kiosco, sin login personal pero sí Legajo+cara). |
| RN-002 | Una Fichada de entrada requiere ubicación dentro del radio de la Sede. |
| RN-003 | El sistema rechaza una nueva entrada si la última Fichada de esa AsignacionSede es una entrada abierta (cualquier origen). La regla es por AsignacionSede: no mira otras sedes de la misma persona. Si igual quedan dos entradas seguidas en la misma sede (datos importados, corrección administrativa o doble toque), se detectan como la anomalía «Entrada con jornada abierta» (CU-SUP-006). |
| RN-004 | El Turno aplicable se resuelve por Contrato del Legajo, día de semana y AsignacionTurno vigente. |
| RN-005 | Tardanza = entrada posterior a inicio de Turno + minutos de gracia. |
| RN-006 | Un Supervisor solo ve empleados de su SupervisorAsignacion en la Sede. |
| RN-007 | Mensajes directos solo entre pares autorizados (empleado↔supervisor, empleado↔dueño, etc.). |
| RN-008 | Todo check-in exige verificación facial; el enrolamiento es en el primer login. Check-out móvil sin facial; kiosco con facial. |
| RN-009 | Un Supervisor/Dueño puede forzar check-out de una jornada abierta con motivo y auditoría; sin GPS ni facial. |
| RN-010 | Una Novedad no modifica Fichada ni cálculo de horas; solo asocia un documento a empleado+sede+fecha. |
| RN-011 | Código de empleado único por Empresa (nullable: varios sin código). |
| RN-012 | DispositivoKiosco pertenece a una Sede; token revocable; pairing con TTL. |
| RN-013 | La sesión del conector MCP (borde técnico, fuera de este modelo) solo se otorga a Usuario owner/supervisor; no crea Fichadas. |
| RN-014 | La política de liquidación de horas pertenece al **Contrato** (no a la Empresa). |
| RN-015 | PreLiquidacion congela totales del período (`draft` → `reviewed` → `exported`); revisado/exportado es inmutable. |
| RN-016 | La distancia a la Sede se calcula con fórmula Haversine (metros). |
| RN-017 | Extra 50%: tiempo trabajado después del fin de turno (día hábil), según política del Contrato. |
| RN-018 | Extra 100%: domingo y/o feriado; sábado con el recargo (50% o 100%) que el Contrato le asigne (por defecto, sin recargo propio). Todos según % configurados en el Contrato. |
| RN-019 | Los minutos de liquidación se redondean al bucket configurado (`hours_round_minutes`). |
| RN-020 | Jornadas abiertas (sin check-out) no inventan cierre para liquidar. |
| RN-021 | El listado de horas puede pedirse en modo summary (solo totales) y el detalle diario bajo demanda. |
| RN-022 | Refrigerio: minutos no remunerados por jornada completa (`break_minutes`); se descuentan de normal → 50% → 100%. |
| RN-023 | Tope diario de extras (`overtime_daily_cap_minutes`) limita 50%+100%; el excedente pasa a normal. |
| RN-024 | La UI de Fichadas agrupa Horas / Anomalías / Pre-liq; Anomalías es frontera de CU-SUP-006. |
| RN-025 | Export con plantilla aplica ExportTemplate sobre el snapshot (no sobre fichadas vivas). |
| RN-026 | Anomalía `missing_checkout`: día pasado con entrada y sin salida. |
| RN-027 | Anomalía `long_open`: día hoy con jornada abierta ≥ 12 h. |
| RN-028 | La CorreccionFichada exige motivo auditado (≥ 5 caracteres). |
| RN-029 | `set_checkout` crea `check_out` con `source=supervisor_corrected`. |
| RN-030 | `adjust_punch` cambia el timestamp de una fichada existente. |
| RN-031 | Corrección administrativa no altera GPS ni facial. |
| RN-032 | Tras corregir, CU-SUP-005 muestra horas recalculadas. |
| RN-033 | Anomalías se calculan en vivo; no hay tabla de “anomalía abierta”. |
| RN-034 | El historial/semáforo se alimenta al corregir (`anomaly_kind` en CorreccionFichada). |
| RN-035 | OpenAI no corrige ni aprueba novedades; solo sugiere. |
| RN-036 | Indicador Doc en Anomalías cruza Novedad (empleado+sede+día). |
| RN-037 | CU-SUP-004 cierra “ahora”; CU-SUP-006 permite horario explícito + listado + edición desde Horas. |

---

## Mapeo dominio ↔ implementación (referencia, no va en diagrama conceptual)

> ICONIX: el modelo de dominio **no** incluye pantallas ni tablas SQL. Esta tabla es solo para trazabilidad futura (CDR).

| Concepto dominio | Entidad técnica (backend) |
|------------------|---------------------------|
| Usuario | `User` |
| Empresa | `Company` |
| Sede | `Factory` (tabla `sites`) |
| Contrato | `Contract` |
| Turno | `Shift` |
| Legajo | `CompanyEmployee` |
| AsignacionSede | `FactoryEmployee` |
| AsignacionTurno | `EmployeeShift` |
| PreLiquidacion | `PreLiquidation` |
| PreLiquidacionLinea | `PreLiquidationLine` |
| Fichada | `TimePunch` (`source`) |
| AuditoriaCheckOutForzado | `ForcedCheckoutAudit` |
| CorreccionFichada | `PunchCorrection` (`reason`, `old_punch_time`, `new_punch_time`, `severity_at_correction`, `novedad_id`, …) |
| Novedad | `DayNotice` (tabla `day_notices`) |
| SupervisorAsignacion | `SupervisorAssignment` |
| MensajeDirecto | `DirectMessage` |
| DispositivoConfianza | `TrustedDevice` |
| DispositivoKiosco | `KioskDevice` (tabla `kiosk_devices`) |

---

## Notas ICONIX

- No incluir boundaries (`PantallaFichada`, botones) en este diagrama.
- No incluir controladores (`AttendanceService`) — aparecen en robustez (PDR).
- Al escribir CU, referenciar conceptos **por nombre** de este glosario.
