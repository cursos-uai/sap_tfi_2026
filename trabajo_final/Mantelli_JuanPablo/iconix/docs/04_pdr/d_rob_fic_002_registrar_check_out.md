# D-ROB-FIC-002 — Análisis de robustez (PDR)

> **CU:** [CU-FIC-002](../03_casos_uso/cu_fic_002_registrar_check_out.md)  
> **Diagrama:** [`d_rob_fic_002_registrar_check_out.puml`](../../diagrams/plantuml/d_rob_fic_002_registrar_check_out.puml)  
> **CORE:** sí

**Criterio oral (profe):** frontera = pantallas prototipo · control = verbos CU · entity = DOM (D-DOM-FIC-002)

## Objetos

### Boundaries — pantallas prototipo

| ID | Rol |
|----|-----|
| **UI-FIC-FICHADA** | Shell fichada |
| **UI-FIC-CHECKOUT** | Jornada en curso + botón Check-out |
| **UI-FIC-ERROR-RADIO** | Fuera de geocerca |
| **UI-LOGIN** | Sesión inválida |

### Controls — verbos del CU

| Control | Función |
|---------|---------|
| **ValidarSesion** | CU-AUTH-001 |
| **RegistrarCheckOut** | Orquesta check-out (Chain server) |
| **ValidarUbicacionGPS** | CU-GPS-001 |

### Entities — DOM FIC-002

Usuario · AsignacionSede · Sede · Fichada · **Jornada**

## Pattern

**Chain of Responsibility** — `build_checkout_chain()` (detalle en D-PAT-FIC-002). Sin facial.

## Includes

`CU-AUTH-001`, `CU-GPS-001`

## Caminos alternativos (en rojo en el diagrama)

| ID (CU) | Condición | Camino en rojo en el diagrama | Objeto propio |
|---------|-----------|-------------------------------|---------------|
| EX-01 | Sin entrada abierta | RegistrarCheckOut → UI-FIC-FICHADA (mensaje de sin entrada abierta) | No |
| EX-02 | Fuera del radio | UI-FIC-ERROR-RADIO (objeto) + Empleado—UI-FIC-ERROR-RADIO—RegistrarCheckOut | Sí |
| EX-03 | Sesión inválida o expirada (include CU-AUTH-001) | UI-LOGIN (objeto) + Empleado—UI-LOGIN—ValidarSesion | Sí |
| EX-04 | Sin AsignacionSede (403) | RegistrarCheckOut → UI-FIC-FICHADA (error) | No |

> Rojo = camino alternativo; la etiqueta de cada conexión roja lleva el ID del CU. Cuando varios caminos comparten el mismo par de objetos, la etiqueta los lista juntos (`EX-xx · EX-yy`). Para los rechazos HTTP (400/403/501) el CU no nombra pantalla: la conexión va hacia la pantalla del caso de uso (supuesto de modelado).

## Checklist

- [x] Boundaries = prototipo (incl. UI-FIC-CHECKOUT)
- [x] Controls = verbos CU (no handlers CoR sueltos)
- [x] Entities = DOM FIC-002 (incl. Jornada)
- [x] Caminos alternativos en rojo (un camino por cada FA/EX del CU)

## Siguiente

→ [D-SEC-FIC-002](../05_cdr/d_sec_fic_002_registrar_check_out.md)
