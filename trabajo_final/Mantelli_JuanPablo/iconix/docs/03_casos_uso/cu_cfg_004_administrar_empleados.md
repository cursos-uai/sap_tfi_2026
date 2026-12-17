# CU-CFG-004 — Administrar empleados

## Nombre

**Administrar empleados y supervisores**

## Objetivo

El **Dueño** **da de alta** **Usuario** con rol Empleado o Supervisor, creando **Legajo** en la **Empresa** con código, puesto y **Contrato**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Alta/edición/desactivación. |
| **Sistema SiCheck** | Crea **Usuario** y **Legajo**. |

## Disparador

El caso de uso comienza cuando el **Dueño** abre la sección **Empleados** de la empresa activa.

## Pre-condición

- Sesión owner; **Empresa** activa.

## Post-condición

- **Legajo** activo con **Usuario** asociado; credenciales entregadas al empleado.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-EMPLEADOS** | Lista, búsqueda, formulario alta, badge Activo. |

## Entidades de dominio

`Usuario`, `Legajo`, `Empresa`, `Contrato`

---

## Pasos trascendentes

1. El Dueño **abre** **UI-CFG-EMPLEADOS**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Dueño **presiona** **+** nuevo empleado.
4. El Dueño **completa** nombre, email, código, puesto, **Contrato**, rol.
5. El Dueño **guarda**.
6. El Sistema **crea** **Usuario** (rol employee/supervisor) y **Legajo**.
7. El Sistema **asigna** contraseña inicial o flujo de activación.
8. El Sistema **muestra** empleado en lista con estado Activo.

---

## Excepciones

### EX-01 — Email duplicado

1. El Sistema **rechaza** con error de email ya registrado.

### EX-02 — Código de empleado duplicado

1. El Dueño **ingresa** un código ya usado en la misma **Empresa**.
2. El Sistema **rechaza** con mensaje: *"El código de empleado «…» ya está en uso en esta empresa."*
3. El Sistema **no crea** / **no actualiza** el **Legajo**.

### FA-01 — Desactivar empleado

1. El Dueño **marca** `activo = false` en **Legajo**.
2. El Sistema **impide** nuevas **Fichada** (vía validación de asignación).

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-CFG-030 | Código empleado único por **Empresa**. |

## Trazabilidad

REQ-FUN-014 · UI-CFG-EMPLEADOS · D-ROB-CFG-004 ⏳
