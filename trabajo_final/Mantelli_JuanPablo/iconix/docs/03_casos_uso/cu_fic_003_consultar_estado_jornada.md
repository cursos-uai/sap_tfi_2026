# CU-FIC-003 — Consultar estado de jornada

## Nombre

**Consultar estado de jornada y fichadas recientes**

## Objetivo

El **Empleado** **consulta** si tiene jornada abierta en una **Sede**, el tiempo transcurrido y el historial reciente de **Fichada**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Consulta estado. |
| **Sistema SiCheck** | Agrega fichadas y calcula estado. |

## Disparador

El caso de uso comienza cuando el **Empleado** abre la pantalla de fichada o elige una **Sede** para ver su jornada.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol Empleado con **AsignacionSede** en la **Sede** consultada.

## Post-condición

- **UI-FIC-FICHADA** refleja `is_checked_in`, hora de entrada y sesiones recientes.
- No se modifica ninguna **Fichada**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-FIC-FICHADA** | Cronómetro, selector sede, historial. |
| **UI-PERFIL** | Datos de sedes y contrato asignado. |

## Entidades de dominio

`AsignacionSede`, `Sede`, `Fichada`, `Jornada`

---

## Pasos trascendentes (camino feliz)

1. El Empleado **abre** **UI-FIC-FICHADA**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Empleado **selecciona** **Sede** (o el Sistema **carga** sede por defecto).
4. El Sistema **consulta** `GET /attendance/punch/status?factory_id=…`.
5. El Sistema **obtiene** última **Fichada** de la **AsignacionSede**.
6. El Sistema **determina** si `is_checked_in` (última es `check_in`).
7. El Sistema **muestra** en **UI-FIC-FICHADA** botón Check-in o Check-out según estado.
8. El Sistema **consulta** sesiones recientes (`/punch/recent-sessions`).
9. El Sistema **muestra** pares entrada/salida en **UI-FIC-FICHADA**.

---

## Caminos alternativos

### FA-01 — Jornada activa (banner)

1. El Sistema **detecta** sesión activa vía `/punch/active-session` (poll ~30 s en el shell de la app).
2. El Sistema **muestra** banner recordatorio con hora de entrada (también si la entrada se abrió en **kiosco**).

### FA-02 — Estado desactualizado tras fichar en kiosco

1. **UI-FIC-FICHADA** **no** hace poll continuo del status de la sede abierta.
2. El Empleado puede seguir viendo botón Check-in hasta **cambiar sede**, **reabrir** la vista o **intentar** fichar.
3. Si intenta check-in con jornada abierta, `CU-FIC-001` **rechaza** (REQ-FUN-025 / 075).

### EX-01 — No asignado a sede

1. El Sistema **retorna** HTTP 403.
2. **UI-FIC-FICHADA** **no muestra** opción de fichar en esa **Sede**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-FIC-010 | Estado derivado de la última **Fichada** por **AsignacionSede**. |
| RN-FIC-011 | Sesiones = pares ordenados check_in → check_out. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001 |

## Trazabilidad

REQ-FUN-028 · UI-FIC-FICHADA · D-ROB-FIC-003 ⏳
