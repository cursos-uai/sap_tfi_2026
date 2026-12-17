# CU-FIC-002 — Registrar check-out

## Nombre

**Registrar salida (check-out) en sede**

## Objetivo

El **Empleado** registra el **fin** de su jornada en la **Sede** donde tiene entrada abierta, validando sesión y GPS.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Confirma salida. |
| **Sistema SiCheck** | Valida y persiste **Fichada** de salida. |

## Disparador

El caso de uso comienza cuando el **Empleado**, con una jornada en curso, presiona **Check-out** en la pantalla de fichada.

## Pre-condición

- Sesión válida (`CU-AUTH-001`).
- Rol Empleado con **AsignacionSede** activa en la **Sede**.
- Existe **Fichada** `check_in` abierta (sin `check_out` posterior) en esa **AsignacionSede**.

## Post-condición

- Existe **Fichada** `check_out` con timestamp y datos GPS.
- La **Jornada** queda cerrada (par entrada/salida).
- **UI-FIC-FICHADA** muestra botón **Check-in** nuevamente.

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-FIC-FICHADA** | Pantalla con cronómetro y botón rojo **Check-out**. |
| **UI-FIC-CHECKOUT** | Estado jornada en curso antes de salida. |
| **UI-FIC-ERROR-RADIO** | Error fuera de geocerca. |

## Entidades de dominio

`Usuario`, `AsignacionSede`, `Sede`, `Fichada`, `Jornada`  

**Diagrama de dominio (CORE):** [`d_dom_fic_002_registrar_check_out.puml`](../../diagrams/plantuml/d_dom_fic_002_registrar_check_out.puml) — solo nombres + relaciones →

---

## Pasos trascendentes (camino feliz)

1. El Empleado **abre** **UI-FIC-FICHADA** con jornada en curso.
2. El Sistema **ejecuta** `CU-AUTH-001` antes de validar la fichada.
3. El Empleado **presiona** botón **Check-out**.
4. El Sistema **valida** el check-out: asignación → check-in abierto → GPS (`CU-GPS-001`) → **persiste** la fichada.
5. El Sistema **crea** **Fichada** `check_out` (último paso) o **aborta** la validación.
6. El Sistema **actualiza** **UI-FIC-FICHADA** mostrando estado sin jornada activa.

---

## Caminos alternativos y excepciones

### EX-01 — Sin entrada abierta

1. El Sistema **aborta** la validación: no hay check-in abierto.
2. El Sistema **responde** mensaje de sin entrada abierta.
3. El Sistema **no crea** la **Fichada**.

### EX-02 — Fuera del radio

1. `CU-GPS-001` **retorna** inválido.
2. El Sistema **muestra** **UI-FIC-ERROR-RADIO**.
3. El Sistema **no crea** **Fichada**.

### EX-03 — Sesión inválida o expirada

1. El Sistema **ejecuta** `CU-AUTH-001`.
2. El Sistema **detecta** token inválido o ausente.
3. El Sistema **redirige** al Empleado a **UI-LOGIN**.
4. El Sistema **no crea** la **Fichada**.

### EX-04 — El Empleado no está asignado a la Sede

1. El Sistema **busca** **AsignacionSede** para el **Usuario** y la **Sede** seleccionada.
2. El Sistema **no encuentra** asignación activa.
3. El Sistema **rechaza** la operación con error 403.
4. El Sistema **no crea** la **Fichada**.

---

## Reglas de negocio

> IDs **locales del CU** (`RN-FIC-*`) para no colisionar con la tabla global del dominio (RN-001/002/003 = entrada/radio/doble entrada).

| ID | Regla |
|----|-------|
| RN-FIC-021 | Solo Empleado puede registrar salida (complementa **RN-001** global). |
| RN-FIC-022 | Salida requiere la misma validación GPS en radio que la entrada (aplica **RN-002** al check-out). |
| RN-FIC-023 | No puede haber check-out sin check-in previo abierto (`CU-FIC-016`). |
| RN-FACE-002 | El check-out **móvil del empleado** no exige verificación facial (**RN-008**; en kiosco sí); tampoco el forzado administrativo (CU-SUP-004 / **RN-009**). |

---

## Relaciones

> **include = Validar…** · **extend = menú**. Satélites: [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md) · `D-CU-CORE-001`.

| Relación | CU |
|----------|-----|
| **<<include>>** | CU-AUTH-001, CU-GPS-001, CU-FIC-010, CU-FIC-016, CU-FIC-017 |
| **<<extend>>** | CU-FIC-003, CU-FIC-012, CU-FIC-015, CU-FIC-018, CU-FIC-019 |
| Relacionado (UI) | Tras el check-out, “nueva entrada” (`CU-FIC-001`) es navegación/ciclo de UI, **no** `<<extend>>` ni `precedes` inverso |
| Relacionado | CU-SUP-004 (check-out forzado sin GPS). El `<<precedes>>` temporal es solo **CU-FIC-001 → CU-FIC-002** (hace falta entrada abierta). |

## Trazabilidad

REQ-FUN-020, 021, 022, 024, 026, 027 · UI-FIC-CHECKOUT · D-ROB-FIC-002 ✅ · D-SEC-FIC-002 ✅ · D-CLA-FIC-002 ✅ · D-PAT-FIC-002 ✅ · TEST-FIC-002 ✅
