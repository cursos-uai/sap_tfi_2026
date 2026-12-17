# CU-CFG-002 — Administrar sedes

## Nombre

**Administrar sedes (geocerca GPS)**

## Objetivo

El **Dueño** **define** **Sede** con dirección, coordenadas y `radioMetros` para validación de **Fichada**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | CRUD de sedes. |
| **Sistema SiCheck** | Persiste **Sede**. |

## Disparador

El caso de uso comienza cuando el **Dueño** abre la sección **Sedes** de la empresa activa.

## Pre-condición

- Sesión owner; **Empresa** activa seleccionada.

## Post-condición

- **Sede** creada/actualizada/desactivada en la **Empresa**.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-SEDES** | Lista sedes, formulario lat/lng/radio, botón **Nueva sede**. |

## Entidades de dominio

`Empresa`, `Sede`

---

## Pasos trascendentes

1. El Dueño **abre** **UI-CFG-SEDES**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Sistema **lista** **Sede** de la **Empresa** activa.
4. El Dueño **presiona** **Nueva sede** o **edita** existente.
5. El Dueño **ingresa** nombre, dirección, latitud, longitud, `radioMetros`.
6. El Dueño **guarda**.
7. El Sistema **valida** rango radio (ej. 10–5000 m).
8. El Sistema **persiste** **Sede**.

---

## Excepciones

### EX-01 — Radio inválido

1. El Sistema **rechaza** valores fuera de rango permitido.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-CFG-010 | Cada **Sede** debe tener coordenadas y radio para fichada GPS. |

## Trazabilidad

REQ-FUN-011 · UI-CFG-SEDES · D-ROB-CFG-002 ⏳
