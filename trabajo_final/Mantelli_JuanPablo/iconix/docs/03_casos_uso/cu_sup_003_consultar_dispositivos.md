# CU-SUP-003 — Consultar dispositivos

## Nombre

**Consultar dispositivos del equipo**

## Objetivo

El **Supervisor** **consulta** los **DispositivoConfianza** registrados por los empleados de su equipo para auditoría de accesos.

## Actores

| Actor | Participación |
|-------|---------------|
| **Supervisor** | Consulta listado. |
| **Sistema SiCheck** | Agrega dispositivos por empleado supervisado. |

## Disparador

El caso de uso comienza cuando el **Supervisor** abre **Dispositivos del equipo**.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol supervisor con **SupervisorAsignacion** en la **Sede**.

## Post-condición

- **UI-SUP-DEVICES** muestra empleado, user-agent, último login.
- No se modifican **DispositivoConfianza**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-SUP-DEVICES** | Lista de dispositivos por empleado. |

## Entidades de dominio

`DispositivoConfianza`, `Usuario`, `SupervisorAsignacion`

---

## Pasos trascendentes (camino feliz)

1. El Supervisor **abre** **UI-SUP-DEVICES**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Sistema **consulta** `GET /attendance/supervisor/team-devices`.
4. El Sistema **filtra** empleados por **SupervisorAsignacion**.
5. El Sistema **agrega** **DispositivoConfianza** por **Usuario**.
6. El Sistema **muestra** listado en **UI-SUP-DEVICES**.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-006 | Solo dispositivos de empleados supervisados. |
| RN-AUTH-004 | Dispositivo registrado en CU-AUTH-002. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001 |

## Trazabilidad

REQ-FUN-043 · UI-SUP-DEVICES · D-ROB-SUP-003 ⏳
