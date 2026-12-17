# CU-NOV-002 — Aprobar o rechazar novedad

## Nombre

**Resolver novedad (aprobar / rechazar)**

## Objetivo

El **Supervisor** o el **Dueño** **aprueba** o **rechaza** una **Novedad** pendiente, opcionalmente con nota. El resultado es solo administrativo: **no** cambia asistencia ni horas.

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Resuelve novedades de empleados que supervisa. |
| **Dueño** | Resuelve novedades de sedes de sus empresas. |
| **Sistema SiCheck** | Valida estado `pending` y persiste resolución. |

## Disparador

El caso de uso comienza cuando el **Supervisor** o **Dueño** abre una **Novedad** pendiente y elige **Aprobar** o **Rechazar**.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- **Novedad** en estado `pending`.
- Permiso sobre la sede/empleado de la novedad.

## Post-condición

- **Novedad** en `approved` o `rejected`, con revisor y timestamp.
- Fichadas y liquidación **sin cambios**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-NOV-DETALLE** | Detalle + acciones aprobar/rechazar + descarga de archivo. |

## Entidades de dominio

`Novedad`, `Usuario`, `Sede`, `SupervisorAsignacion`

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-NOV-DETALLE** de una novedad pendiente.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Supervisor **elige** aprobar o rechazar (nota opcional).
4. El Sistema **persiste** el nuevo estado y auditoría de revisión.
5. El Sistema **actualiza** la lista; el indicador del día sigue mostrando que hay documento.

## Flujos alternos

### FA-01 — Ya resuelta
1. El Sistema **rechaza** (no está `pending`).

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-NOV-001 | Resolver no altera fichadas ni liquidación. |
| RN-NOV-003 | Solo supervisor/dueño autorizados pueden resolver. |

## Trazabilidad

REQ-FUN-061 · UI-NOV-DETALLE · D-ROB-NOV-002 ⏳ (fuera de CORE)
