# Contexto y alcance — SiCheck

## 1. Contexto del problema

**SIJAM** y empresas similares contratan personal que presta servicios en **plantas o sedes de clientes** (obras, fábricas, talleres). Es necesario registrar de forma confiable **quién estuvo presente, cuándo entró y cuándo salió**, para:

- Control operativo diario (supervisores).
- Liquidación de horas y cumplimiento contractual (RRHH / administración).

Los métodos tradicionales (planilla en papel, fichada manual sin validación) no garantizan que la persona esté físicamente en la sede asignada ni facilitan detectar inconsistencias (salida faltante, jornada abierta) antes de liquidar.

---

## 2. Visión del producto

**SiCheck** es una aplicación web progresiva (PWA) que permite a los **empleados** marcar entrada y salida desde el celular, validando que se encuentren **dentro del radio GPS** de la sede asignada y, en el check-in, la **identidad facial**. **Supervisores** y **dueños/administradores** consultan el estado del equipo, revisan **horas / pre-liquidación** y **anomalías**, corrigen fichadas con auditoría, gestionan novedades/documentos del día y configuran la operación (empresas, sedes, contratos, turnos, asignaciones).

**URL de producción (referencia):** `https://sicheck.sicorpsrl.com.ar`

---

## 3. Objetivos del sistema

| ID | Objetivo |
|----|----------|
| OBJ-01 | Registrar fichadas de entrada/salida con hora y ubicación auditables. |
| OBJ-02 | Impedir fichadas fuera del perímetro geográfico configurado por sede. |
| OBJ-03 | Permitir configuración multi-empresa, multi-sede, contratos y turnos. |
| OBJ-04 | Ofrecer tablero de supervisión con estado vs turno (presente, tarde, ausente, en jornada, etc.). |
| OBJ-05 | Calcular horas del equipo (normal / 50% / 100%) según política de contrato y ofrecer **pre-liquidación** + export (CSV / plantilla; stub hacia Libro de Sueldos Digital). |
| OBJ-06 | Detectar inconsistencias de fichada (p. ej. sin salida) y permitir **corrección auditada** por supervisor/dueño. |
| OBJ-07 | Reforzar el check-in con verificación facial 1:1 (enrolamiento en el **primer login**; verify en cada entrada). |
| OBJ-08 | Ofrecer **kiosco** (tablet compartida) por sede para fichar sin smartphone propio. |
| OBJ-09 | Comunicación interna por sede (mensajes directos y comunicados) y **novedades/documentos del día**. |
| OBJ-10 | Exportar reportes de asistencia (PDF/CSV) y, vía **MCP Claude**, consulta de solo lectura (tablero / horas) en lenguaje natural. |

---

## 4. Alcance

### Dentro del alcance (v1 documentada)

- Autenticación por email/contraseña (JWT).
- Roles: **Dueño**, **Supervisor**, **Empleado**.
- CRUD de empresa, sede, contrato, turno, empleado y asignaciones (dueño).
- Fichada check-in / check-out con validación GPS (empleado).
- **Reconocimiento facial:** enrolamiento obligatorio en el **primer login** (si facial configurado); verificación 1:1 en cada check-in móvil/kiosco. Check-out móvil solo GPS; check-out kiosco con facial. Storyboard en el [prototipo GUI](../05_prototipos/prototipo_gui.md).
- **Tablero del día** (estado vs turno, filtros / KPI operativos).
- **Horas del equipo y pre-liquidación** (`CU-SUP-005`): preview N/50/100, solapas Horas / Anomalías / Pre-liq, snapshot exportable.
- **Anomalías e inconsistencias** (`CU-SUP-006`): lista, corrección con motivo + auditoría; capas opcionales Doc/IA/historial.
- **Novedades / documentos del día** (`CU-NOV-*`): adjunto y estado sin alterar por sí solos las fichadas.
- **Kiosco por sede:** emparejamiento con código, fichada por legajo + cara (`CU-KIO-*`).
- **Conector MCP Claude:** owner/supervisor autorizan a Claude (OAuth) para consultar activos, tablero y horas (`CU-MCP-*`; solo lectura).
- **Check-out forzado** por supervisor/dueño con motivo y auditoría (sin GPS ni facial).
- Mensajería directa y broadcast por sede.
- Registro de dispositivos de confianza al login.
- Reportes de asistencia PDF/CSV (`CU-SUP-002`).

### Fuera del alcance (v1) — candidatos a versión futura

- **Liquidación de sueldos completa** / integración productiva al Libro de Sueldos Digital (ARCA): en v1 solo export CSV/plantilla y **stub** del exporter ARCA.
- Política facial configurable por sede/empresa (hoy es global para todo el despliegue).
- Notificaciones push nativas (iOS/Android store).
- App nativa en stores.
- Planificación automática de turnos / optimización de dotación.
- Biométricos hardware (huella, tarjeta).
- Escritura vía MCP (crear/corregir fichadas desde el asistente).

---

## 5. Supuestos y dependencias

| ID | Supuesto |
|----|----------|
| SUP-01 | El empleado dispone de smartphone con GPS y navegador moderno. |
| SUP-02 | El empleado otorga permiso de ubicación al usar la fichada. |
| SUP-03 | Cada sede tiene coordenadas y radio configurados por el dueño. |
| SUP-04 | La conectividad móvil es suficiente para llamar a la API al fichar. |
| SUP-05 | El dispositivo tiene cámara frontal y el servicio de comparación biométrica (AWS) está configurado en el despliegue. |
| SUP-06 | La política de horas extras / redondeo vive en el **Contrato** configurado por el dueño. |

---

## 6. Stakeholders

| Stakeholder | Interés |
|-------------|---------|
| Dueño / administrador SIJAM | Configurar operación, altas, pre-liq / export, MCP |
| Supervisor de planta | Tablero del día, horas, anomalías, comunicación |
| Empleado de campo | Fichar rápido (app o kiosco) y sin fricción |
| RRHH / administración | Horas, pre-liquidación y reportes CSV/PDF |
| Docente / evaluador TP | Trazabilidad ICONIX del diseño (5 CORE + anexos) |
