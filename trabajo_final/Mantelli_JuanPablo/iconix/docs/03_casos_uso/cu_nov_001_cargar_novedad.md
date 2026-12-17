# CU-NOV-001 — Cargar novedad / documento del día

## Nombre

**Cargar novedad (motivo + archivo) para una fecha**

## Objetivo

El **Empleado**, el **Supervisor** o el **Dueño** **registra** una **Novedad** asociada a un empleado, una **Sede** y una **fecha** (pasada, hoy o futura), con motivo y archivo adjunto.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Carga novedad sobre sí mismo → estado `pending`. |
| **Supervisor** | Carga sobre empleado de su `SupervisorAsignacion` → queda `approved`. |
| **Dueño** | Carga sobre empleado de su empresa → queda `approved`. |
| **Sistema SiCheck** | Valida permisos, persiste archivo y **Novedad**. |

## Disparador

El caso de uso comienza cuando el usuario elige **Cargar novedad** para un empleado y una fecha.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Empleado asignado a la **Sede**.
- Motivo ≥ 5 caracteres; archivo PDF/JPG/PNG/WEBP ≤ 10 MB.

## Post-condición

- Existe **Novedad** con archivo.
- **No** se modifican **Fichada**, **EstadoAsistencia** ni horas de liquidación.
- El tablero / horas del día pueden mostrar indicador de documento.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-NOV-LISTA** | Listado y filtros de novedades. |
| **UI-NOV-ALTA** | Formulario fecha, sede, motivo, archivo (± empleado). |

## Entidades de dominio

`Novedad`, `Usuario`, `Sede`, `AsignacionSede`, `SupervisorAsignacion`

---

## Pasos trascendentes (camino feliz)

1. El actor **abre** **UI-NOV-ALTA**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El actor **elige** sede, fecha, motivo y archivo (y empleado si no es él mismo).
4. El Sistema **valida** permisos y archivo.
5. El Sistema **guarda** el archivo en Object Storage (bucket `uploads`) y **persiste** la **Novedad** con la clave del objeto (`pending` o `approved` según actor).
6. El Sistema **muestra** confirmación en **UI-NOV-LISTA**.

## Flujos alternos

### FA-01 — Sin permiso de sede/empleado
1. El Sistema **rechaza** con 403.

### FA-02 — Archivo inválido
1. El Sistema **rechaza** (tipo o tamaño).

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-NOV-001 | Aprobar/rechazar/cargar novedad no altera fichadas ni liquidación. |
| RN-NOV-002 | Carga por supervisor/dueño queda aprobada automáticamente. |
| RN-NOV-003 | El binario vive en Neon Object Storage (`uploads`); en BD solo la clave (`file_storage_key`). |

## Trazabilidad

REQ-FUN-060 · UI-NOV-* · D-ROB-NOV-001 ⏳ (fuera de CORE)
