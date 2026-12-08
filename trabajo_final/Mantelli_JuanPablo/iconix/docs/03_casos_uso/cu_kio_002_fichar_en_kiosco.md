# CU-KIO-002 — Fichar en kiosco

## Nombre

**Registrar entrada/salida en tablet compartida de sede**

## Objetivo

Una tablet **emparejada** a una **Sede** permite al **Empleado** fichar sin login personal: ingresa **código de empleado (legajo)**, confirma identidad facial y el Sistema crea una **Fichada** con origen `kiosk`.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Ingresa legajo y presenta rostro (sin cuenta en la tablet). |
| **Sistema SiCheck** | Autentica dispositivo, resuelve legajo, verifica facial, GPS y persiste **Fichada**. |
| **Servicio de reconocimiento facial** | Comparación 1:1 (secundario). |

## Disparador

El caso de uso comienza cuando el **Empleado** ingresa su código de legajo en la tablet emparejada de la sede.

## Pre-condición

- Existe **DispositivoKiosco** activo y emparejado (`CU-KIO-001` + pair).
- El **Empleado** tiene **Legajo** con código único en la **Empresa** y **AsignacionSede** activa en esa **Sede**.
- El **Usuario** tiene foto enrolada (enrolamiento en **primer login** — `CU-AUTH-002` / `CU-FACE-001` modo enrol).
- Facial AWS configurado en el despliegue.

## Post-condición

- Existe **Fichada** `check_in` o `check_out` con `origen=kiosk`, coordenadas y distancia.
- La jornada abierta es la misma que vería el celular en esa **Sede** (`CU-FIC-001`/`002` / `CU-FIC-003`).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-KIO-PAIR** | Pantalla `/kiosk` — ingreso de código de emparejamiento. |
| **UI-KIO-FICHADA** | Reloj, sede, legajo, confirmar con rostro. |
| **UI-FIC-FACE** | Cámara verify (mismo boundary que móvil). |

## Entidades de dominio

`DispositivoKiosco`, `Legajo`, `AsignacionSede`, `Sede`, `Usuario`, `Fichada`

---

## Pasos trascendentes (camino feliz — ya emparejado)

1. La tablet **abre** **UI-KIO-FICHADA** (token de dispositivo en storage local).
2. El Sistema **valida** el token (`GET /kiosk/session`) y **muestra** nombre de **Sede**.
3. El Empleado **ingresa** su código de empleado.
4. El Sistema **resuelve** **Legajo** + **Usuario** en esa **Sede** (`POST /kiosk/resolve`).
5. El Sistema **verifica** que el **Usuario** tenga foto enrolada; si no, **rechaza** pidiendo enrolamiento en SiCheck (login).
6. El Sistema **indica** si la acción será entrada o salida según última **Fichada**.
7. El Empleado **presiona** *Confirmar con rostro*.
8. El Sistema **muestra** **UI-FIC-FACE** (verify) y **compara** 1:1 (`POST /kiosk/verify-face`).
9. El Sistema **obtiene** GPS de la tablet (o coordenadas de la **Sede** como fallback de terminal fija).
10. El Sistema **ejecuta** validación de geocerca (`CU-GPS-001`).
11. El Sistema **crea** **Fichada** con `origen=kiosk` (`POST /kiosk/punch`).
12. El Sistema **muestra** confirmación y **vuelve** a pedir legajo.

### Emparejamiento inicial (una vez por tablet)

1. La tablet **abre** **UI-KIO-PAIR**.
2. El operador **ingresa** el código de `CU-KIO-001`.
3. El Sistema **emite** `device_token` y la tablet lo **guarda**.

---

## Caminos alternativos y excepciones

### EX-01 — Sin rostro enrolado

1. El Sistema **responde** que el empleado debe registrar el rostro al iniciar sesión en SiCheck.
2. El Sistema **no crea** **Fichada**.

### EX-02 — Ya tiene entrada abierta / sin entrada para salida

1. Igual que móvil: el Sistema **rechaza** con mensaje en español (jornada compartida celu/kiosco).

### EX-03 — Fuera de radio GPS

1. El Sistema **muestra** distancia y radio permitidos en español.
2. El Sistema **no crea** **Fichada**.

### EX-04 — Dispositivo revocado

1. El Sistema **responde** 401.
2. La tablet **vuelve** a **UI-KIO-PAIR**.

---

## Nota de sincronización con el celular

- La pantalla **UI-FIC-FICHADA** del celular **no se actualiza sola** si el check-in ocurrió en kiosco (refresca al abrir/cambiar sede o tras fichar).
- El aviso flotante de “fichada activa” **puede** aparecer vía poll ~30 s (`CU-FIC-003` / `active-session`).
- Si el empleado intenta check-in en el celular con jornada ya abierta (kiosco u otro canal), `CU-FIC-001` **rechaza** con mensaje claro (REQ-FUN-025).

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-KIO-010 | El kiosco **no enrola** rostros; solo verifica. |
| RN-KIO-011 | Código de empleado único por **Empresa** (REQ-FUN-014). |
| RN-KIO-012 | Entrada abierta es por **AsignacionSede**, independiente del canal (`mobile` / `kiosk`). |
| RN-KIO-013 | Check-in y check-out en kiosco exigen facial + geocerca. |

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** | `CU-GPS-001`, `CU-FACE-001` (solo verify) |
| **<<precedes>>** | `CU-KIO-001` (emparejamiento) |
| Comparte jornada con | `CU-FIC-001`, `CU-FIC-002`, `CU-FIC-003` |

## Trazabilidad

REQ-FUN-073, 025, 070, 071, 074, 075 · UI-KIO-* · app `Kiosk.js` · API `/kiosk/*`
