# CU-FIC-001 — Registrar check-in

## Nombre

**Registrar entrada (check-in) en sede**

## Objetivo

El **Empleado** registra el inicio de su jornada en una **Sede** asignada, validando sesión, **ubicación GPS** dentro del radio y **identidad facial** (1:1 con foto enrolada) antes de persistir la **Fichada**.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Inicia el caso de uso; selecciona sede y confirma entrada. |
| **Sistema SiCheck** | Valida sesión, asignación, geocerca, facial y persiste la **Fichada**. |

## Disparador

El caso de uso comienza cuando el **Empleado** selecciona una **Sede** y presiona **Check-in** en la pantalla de fichada.

## Pre-condición

- El Empleado tiene sesión iniciada (`CU-AUTH-001` / `CU-AUTH-002`).
- El Empleado tiene rol `employee`.
- Existe un **Legajo** activo y una **AsignacionSede** vigente para la **Sede** elegida.
- La **Sede** tiene coordenadas (`latitud`, `longitud`) y `radioMetros` configurados.
- El Empleado **no** tiene una **Fichada** de entrada abierta (sin salida correspondiente) en esa sede.
- El Empleado **tiene foto enrolada** (gate obligatorio en el primer login; si faltaba, se completa antes vía `<<extend>>` `CU-FIC-014`).

## Post-condición

- Existe una **Fichada** de tipo `check_in` asociada a la **AsignacionSede** y la **Sede**.
- La **Fichada** registra: timestamp, latitud, longitud, distancia en metros y `origen=mobile`.
- La pantalla **UI-FIC-FICHADA** muestra jornada **en curso** (botón Check-out y cronómetro).

## Boundaries (GUI)

| ID | Elemento |
|----|----------|
| **UI-FIC-FICHADA** | Pantalla principal de fichada: selector de **Sede**, botón Check-in / Check-out. |
| **UI-FIC-CHECKIN** | Estado con botón verde **Check-in** (tras sede elegida). |
| **UI-FIC-FACE** | Cámara / captura para enrolar o verificar identidad antes de persistir. |
| **UI-FIC-ERROR-RADIO** | Mensaje de error cuando el Empleado está fuera del radio de la **Sede**. |

## Entidades de dominio involucradas

`Usuario`, `Legajo`, `AsignacionSede`, `Sede`, `Fichada`  

**Diagrama de dominio (CORE):** [`d_dom_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_dom_fic_001_registrar_check_in.puml) — solo nombres + relaciones →

---

## Pasos trascendentes (camino feliz, voz activa)

> **UI (móvil):** GPS → facial → API.  
> **Servidor (Chain):** asignación → face → sin entrada abierta → GPS → persistir (`build_checkin_chain`).

1. El Empleado **abre** la pantalla **UI-FIC-FICHADA**.
2. El Sistema **ejecuta** `CU-AUTH-001` y **valida** la sesión del **Usuario**.
3. El Sistema **muestra** en **UI-FIC-FICHADA** la lista de **Sedes** de sus **AsignacionSede** activas.
4. El Empleado **selecciona** una **Sede** en el selector.
5. El Empleado **presiona** el botón **Check-in** en **UI-FIC-FICHADA**.
6. El Sistema **solicita** al dispositivo la ubicación GPS del Empleado.
7. El Sistema **abre** **UI-FIC-FACE** y **ejecuta** `CU-FACE-001` (verificar; si faltaba enrol → `<<extend>>` `CU-FIC-014` y luego verify).
8. El Sistema **envía** a la API sede + GPS + token facial y **corre** la Chain: validar asignación (`CU-FIC-010`), face, transición de entrada (`CU-FIC-011`), geocerca Haversine (`CU-GPS-001`).
9. El Sistema **crea** y **persiste** una **Fichada** `check_in` (timestamp, coordenadas, distancia, `origen=mobile`).
10. El Sistema **actualiza** **UI-FIC-FICHADA** mostrando jornada en curso y botón **Check-out**.

---

## Caminos alternativos y excepciones (voz activa)

### FA-01 — El Empleado no otorga permiso de GPS

1. El dispositivo **rechaza** el permiso de ubicación.
2. El Sistema **muestra** en **UI-FIC-FICHADA** un mensaje indicando que la ubicación es obligatoria para fichar.
3. El Sistema **no crea** la **Fichada**.

### FA-02 — El Empleado está fuera del radio (<<extend>> CU-FIC-012 · falla CU-GPS-001)

1. El Sistema **calcula** la distancia (Haversine) y **detecta** que supera `radioMetros`.
2. El Sistema **muestra** **UI-FIC-ERROR-RADIO** con la distancia actual y el radio permitido.
3. El Sistema **rechaza** el check-in.
4. El Sistema **no crea** la **Fichada**.

### FA-03 — El Empleado ya tiene entrada abierta

1. El Sistema **consulta** la última **Fichada** de la **AsignacionSede**.
2. El Sistema **detecta** que el tipo es `check_in` sin `check_out` posterior (puede haberse abierto en celular o en kiosco).
3. El Sistema **muestra** mensaje: *"Ya tenés una entrada abierta (puede ser del celular o del kiosco). Primero registrá la salida."*
4. El Sistema **no crea** una nueva **Fichada**.

> **Nota UI:** **UI-FIC-FICHADA** no se sincroniza sola en tiempo real si el check-in fue en kiosco; el rechazo ocurre al intentar fichar. El banner de fichada activa puede actualizarse ~cada 30 s (`CU-FIC-003`).

### FA-04 — El Empleado no está asignado a la Sede

1. El Sistema **busca** **AsignacionSede** para el **Usuario** y la **Sede** seleccionada.
2. El Sistema **no encuentra** asignación activa.
3. El Sistema **rechaza** la operación con error 403.
4. El Sistema **no crea** la **Fichada**.

### FA-05 — Sesión inválida o expirada

1. El Sistema **ejecuta** `CU-AUTH-001`.
2. El Sistema **detecta** token inválido o ausente.
3. El Sistema **redirige** al Empleado a **UI-LOGIN**.
4. El Sistema **no crea** la **Fichada**.

### FA-06 — Verificación facial rechazada (include CU-FACE-001 · <<extend>> CU-FIC-013 reintento)

1. El Sistema **muestra** **UI-FIC-FACE** y **ejecuta** `CU-FACE-001`.
2. El Sistema **rechaza** la verificación (rostro no coincide o captura inválida).
3. El Sistema **no crea** la **Fichada** y **permite** reintento en **UI-FIC-FACE** (`CU-FIC-013`).

> **Nota:** Storyboard en el [prototipo GUI](../05_prototipos/prototipo_gui.md). El check-out móvil **no** exige facial.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-001 | Solo un **Usuario** con rol Empleado puede registrar **Fichada** de entrada. |
| RN-002 | La **Fichada** de entrada requiere ubicación dentro de `radioMetros` de la **Sede**. |
| RN-003 | El sistema rechaza el check-in si ya hay una entrada abierta en esa **AsignacionSede** (FA-03); no mira otras sedes de la misma persona. Es una validación al fichar, no una garantía sobre todos los datos: si igual quedan dos entradas seguidas en la misma sede, CU-SUP-006 las detecta como la anomalía «Entrada con jornada abierta». |
| RN-008 | El check-in **exige** verificación facial 1:1 OK (`CU-FACE-001` / REQ-FUN-070) antes de persistir; enrol en primer login. |
| RN-016 | La distancia se calcula con fórmula Haversine entre coordenadas del Empleado y de la **Sede**. |

---

## Relaciones con otros CU

> Criterio oral: **include = Validar…** · **extend = menú / opcional**. Detalle y satélites: [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md) · diagrama `D-CU-CORE-001`.

| Relación | Caso de uso | Descripción |
|----------|-------------|-------------|
| **<<include>>** | `CU-AUTH-001` | Validar sesión. |
| **<<include>>** | `CU-GPS-001` | Validar ubicación GPS. |
| **<<include>>** | `CU-FACE-001` | Validar identidad facial. |
| **<<include>>** | `CU-FIC-010` | Validar asignación a sede. |
| **<<include>>** | `CU-FIC-011` | Validar transición de entrada (sin jornada abierta). |
| **<<extend>>** | `CU-FIC-003` | Menú: consultar estado de jornada. |
| **<<extend>>** | `CU-FIC-012` | Menú/error: gestionar fuera de radio. |
| **<<extend>>** | `CU-FIC-013` | Menú: reintentar verificación facial. |
| **<<extend>>** | `CU-FIC-014` | Menú/gate: completar enrolamiento facial. |
| **<<extend>>** | `CU-FIC-015` | Menú: seleccionar / cambiar sede. |
| **<<precedes>>** | `CU-FIC-002` | El check-out requiere un check-in previo abierto. |

---

## Trazabilidad

| Artefacto | ID |
|-----------|-----|
| Requerimientos | REQ-FUN-020, 021, 022, 023, 025, 027, 070 |
| Boundary | UI-FIC-FICHADA, UI-FIC-CHECKIN, UI-FIC-ERROR-RADIO, UI-FIC-FACE |
| Prototipo | [prototipo HTML](https://sicheck.sicorpsrl.com.ar/prototipo-sicheck.html) → rol Empleado → Fichada — Entrada · también pestaña **Prototipo GUI** del [Atlas](https://sicheck.sicorpsrl.com.ar/atlas/) |
| Dominio | `D-DOM-FIC-001` ✅ [`d_dom_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_dom_fic_001_registrar_check_in.puml) |
| Diagrama robustez | `D-ROB-FIC-001` ✅ [`d_rob_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_rob_fic_001_registrar_check_in.puml) |
| Diagrama secuencia | `D-SEC-FIC-001` ✅ [`d_sec_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_sec_fic_001_registrar_check_in.puml) |
| Diagrama clases | `D-CLA-FIC-001` ✅ [`d_cla_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_cla_fic_001_registrar_check_in.puml) |
| Patrón | `D-PAT-FIC-001` ✅ Adapter FACE (+ Chain en `build_checkin_chain`) |
| Test | `TEST-FIC-001` ✅ [`test_fic_001_registrar_check_in.md`](../06_vv/test_fic_001_registrar_check_in.md) |

---

## Verbos clave (validación voz activa)

| Verbo | Actor | Acción sobre |
|-------|-------|--------------|
| **abre** | Empleado | UI-FIC-FICHADA |
| **valida** | Sistema | sesión del Usuario |
| **muestra** | Sistema | lista de Sedes |
| **selecciona** | Empleado | Sede |
| **presiona** | Empleado | botón Check-in |
| **solicita** | Sistema | ubicación GPS |
| **abre** | Sistema | UI-FIC-FACE |
| **verifica** | Sistema | identidad facial / última Fichada |
| **calcula** | Sistema | distancia a la Sede (Haversine) |
| **crea** | Sistema | Fichada check_in |
| **persiste** | Sistema | Fichada |
| **actualiza** | Sistema | UI-FIC-FICHADA |
| **rechaza** | Sistema | check-in (fuera de radio / facial / ya ingresado) |

---

## Diagrama de robustez asociado

`diagrams/plantuml/d_rob_fic_001_registrar_check_in.puml` ✅ *(PDR)*
