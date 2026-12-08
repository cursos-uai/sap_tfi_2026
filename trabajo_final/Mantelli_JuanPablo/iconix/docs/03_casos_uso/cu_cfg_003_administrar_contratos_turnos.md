# CU-CFG-003 — Administrar contratos y turnos

## Nombre

**Administrar contratos y turnos**

## Objetivo

El **Dueño** **define** **Contrato** por **Empresa** (incluye política de liquidación de horas) y los **Turno** recurrentes (día, horario, tolerancia) asociados.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Configura contratos y turnos. |
| **Sistema SiCheck** | Persiste **Contrato** y **Turno**. |

## Disparador

El caso de uso comienza cuando el **Dueño** abre la sección **Contratos y turnos** de la empresa activa.

## Pre-condición

- Sesión owner; **Empresa** activa.

## Post-condición

- **Contrato** y **Turno** disponibles para asignación a **Legajo**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-CONTRATOS** | Pestaña contratos. |
| **UI-CFG-TURNOS** | Grilla días/horarios por contrato. |

## Entidades de dominio

`Empresa`, `Contrato`, `Turno`

---

## Pasos trascendentes

1. El Dueño **abre** **UI-CFG-CONTRATOS** / **UI-CFG-TURNOS**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Dueño **crea** **Contrato** (nombre, ej. "REX") y **configura** liquidación (redondeo, extras, refrigerio, tope).
4. El Dueño **agrega** **Turno** por día: hora inicio, fin, `minutosGracia`.
5. El Dueño **guarda**.
6. El Sistema **persiste** **Contrato** (con política) y **Turno** vinculados.

---

## Caminos alternativos

### FA-01 — Turno nocturno

1. El Dueño **configura** hora fin menor que inicio (cruza medianoche).
2. El Sistema **marca** turno como nocturno en lógica de asistencia.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-CFG-020 | **Turno** pertenece a un **Contrato**. |
| RN-CFG-021 | La política de liquidación de horas (extras / refrigerio / tope / redondeo) pertenece al **Contrato**. |
| RN-CFG-022 | Día de semana convención 0=domingo (detalle de **RN-004** Turno). |

## Trazabilidad

REQ-FUN-012, REQ-FUN-013 · UI-CFG-CONTRATOS, UI-CFG-TURNOS · D-ROB-CFG-003 ⏳
