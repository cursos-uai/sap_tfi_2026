# CU-SUP-002 — Exportar reportes

## Nombre

**Exportar reportes de asistencia (PDF / CSV)**

## Objetivo

El **Supervisor** o **Dueño** **genera** un archivo PDF o CSV con **Fichada** y estados de asistencia para un rango de fechas, **Sede** y opcionalmente un empleado.

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Solicita export de su equipo. |
| **Dueño** | Export sobre sus empresas. |
| **Sistema SiCheck** | Agrega datos y genera archivo. |

## Disparador

El caso de uso comienza cuando el **Supervisor** o **Dueño** elige rango de fechas y sede y presiona **Exportar** (PDF o CSV).

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rango de fechas ≤ 62 días.
- Permisos sobre **Sede** consultada.

## Post-condición

- El navegador **descarga** archivo PDF o CSV.
- No se modifican datos de dominio.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-SUP-REPORTES** | Filtros fecha/sede/empleado, botones **PDF** y **CSV**. |

## Entidades de dominio

`Fichada`, `Jornada`, `AsignacionSede`, `Sede`, `Turno`, `EstadoAsistencia`

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-SUP-REPORTES**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Supervisor **selecciona** fecha desde, fecha hasta, **Sede** y empleado (opcional).
4. El Supervisor **presiona** **PDF** o **CSV**.
5. El Sistema **valida** rango ≤ 62 días.
6. El Sistema **consulta** **Fichada** y estados del período.
7. El Sistema **genera** documento (PDF vía servicio de reportes o CSV).
8. El Sistema **devuelve** archivo como descarga HTTP.
9. El navegador **guarda** el archivo localmente.

---

## Caminos alternativos

### EX-01 — Rango excedido

1. El Sistema **rechaza** con mensaje de límite 62 días.

### EX-02 — Sin datos

1. El Sistema **genera** reporte vacío o con encabezados solamente.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-SUP-020 | Máximo 62 días por export. |
| RN-006 | Supervisor solo exporta empleados supervisados. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001 |

## Trazabilidad

REQ-FUN-042, REQ-FUN-044 · UI-SUP-REPORTES · D-ROB-SUP-002 ⏳
