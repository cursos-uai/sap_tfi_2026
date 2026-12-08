# CU-CFG-001 — Administrar empresas

## Nombre

**Administrar empresas**

## Objetivo

El **Dueño** **crea**, **lista** y **selecciona** **Empresa** como unidad organizacional raíz de su operación.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Administrador. |
| **Sistema SiCheck** | Persiste **Empresa**. |

## Disparador

El caso de uso comienza cuando el **Dueño** abre la sección **Empresas** del panel de administración.

## Pre-condición

- Sesión válida; rol `owner`.

## Post-condición

- **Empresa** creada o listada; contexto activo en UI de configuración.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-EMPRESA** | Selector y formulario de **Empresa**. |

## Entidades de dominio

`Empresa`, `Usuario`

---

## Pasos trascendentes

1. El Dueño **abre** **UI-CFG-EMPRESA**.
2. El Sistema **ejecuta** `CU-AUTH-001` y **valida** rol owner.
3. El Dueño **presiona** **Nueva empresa** o **selecciona** existente.
4. El Dueño **completa** nombre y **guarda**.
5. El Sistema **crea** o **actualiza** **Empresa** vinculada al **Usuario** dueño.
6. El Sistema **muestra** **Empresa** en selector activo.

---

## Excepciones

### EX-01 — No owner

1. El Sistema **responde** HTTP 403.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-CFG-001 | Solo **Dueño** accede a `/management/*`. |

## Trazabilidad

REQ-FUN-010 · UI-CFG-EMPRESA · D-ROB-CFG-001 ⏳
