# D-ROB-FIC-001 — Análisis de robustez (PDR)

> **CU:** [CU-FIC-001 — Registrar check-in](../03_casos_uso/cu_fic_001_registrar_check_in.md)  
> **Diagrama:** [`d_rob_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_rob_fic_001_registrar_check_in.puml)

---

## Objetivo del diagrama

Vincular el texto del caso de uso con objetos **boundary**, **control** y **entity** (ICONIX — Milestone 2 / PDR).

**Criterio oral (profe):**
- **Frontera** = pantallas del **prototipo**
- **Control** = **verbos** de la especificación del CU
- **Entidad** = elementos del **diagrama de dominio** (D-DOM-FIC-001)

Reglas ICONIX aplicadas:

- Actores solo hablan con **boundaries**.
- Boundaries hablan con **controls** (y actores).
- Entities solo hablan con **controls**.
- Controls pueden hablar con boundaries, entities u otros controls.
- Mensajes en **voz activa** (verbos).

---

## Objetos identificados

### Boundaries (<<boundary>>) — pantallas prototipo

| ID | Nombre robustez | Implementación |
|----|-----------------|----------------|
| **UI-FIC-FICHADA** | PantallaFichada | `FactoryAttendance.js` — selector sede, jornada |
| **UI-FIC-CHECKIN** | BotonCheckIn | Estado / botón Check-in en la misma UI |
| **UI-FIC-FACE** | CapturaFacial | `FaceCaptureModal.js` — enrol / verify |
| **UI-FIC-ERROR-RADIO** | MensajeErrorGeocerca | Error distancia GPS |
| **UI-LOGIN** | PantallaLogin | Sesión inválida (FA-05) |

### Controls (<<control>>) — verbos del CU

| Control | Verbo / función | Código (referencia) |
|---------|-----------------|---------------------|
| **ValidarSesion** | Validar sesión (CU-AUTH-001) | `get_current_user()` |
| **ListarSedesAsignadas** | Mostrar / listar sedes | `GET /attendance/my-factories` |
| **RegistrarCheckIn** | Registrar / orquestar check-in | `check_in_v2()` + Chain |
| **ValidarUbicacionGPS** | Validar / calcular geocerca (CU-GPS-001) | `validate_location()` |
| **VerificarIdentidadFacial** | Verificar / enrolar (CU-FACE-001) | `face.py` + Rekognition |

### Entities (<<entity>>) — DOM FIC-001

| Dominio | Modelo backend |
|---------|----------------|
| **Usuario** | `User` |
| **Legajo** | `CompanyEmployee` |
| **AsignacionSede** | `FactoryEmployee` |
| **Sede** | `Factory` (`sites`) |
| **Fichada** | `TimePunch` |

---

## Flujo principal (mensajes)

1. Empleado **abre** UI-FIC-FICHADA  
2. ValidarSesion **valida** Usuario  
3. ListarSedesAsignadas **obtiene** Legajo → AsignacionSede → Sedes → **muestra** lista  
4. Empleado **presiona** UI-FIC-CHECKIN  
5. VerificarIdentidadFacial en UI-FIC-FACE (**include** CU-FACE-001)  
6. RegistrarCheckIn **corre** Chain: asignación / Legajo · sin entrada abierta · GPS · **crea** Fichada  
7. UI-FIC-FICHADA **muestra** jornada en curso  

---

## Caminos alternativos (en rojo en el diagrama)

| ID (CU) | Condición | Camino en rojo en el diagrama | Objeto propio |
|---------|-----------|-------------------------------|---------------|
| FA-01 | Permiso GPS denegado | RegistrarCheckIn → UI-FIC-FICHADA (mensaje: ubicación obligatoria) | No |
| FA-02 | Fuera de radio (<<extend>> CU-FIC-012) | UI-FIC-ERROR-RADIO (objeto) + Empleado—UI-FIC-ERROR-RADIO—RegistrarCheckIn | Sí |
| FA-03 | Entrada ya abierta (RN-003) | RegistrarCheckIn → UI-FIC-FICHADA (mensaje de rechazo) | No |
| FA-04 | Sin AsignacionSede (403) | RegistrarCheckIn → UI-FIC-FICHADA (error) | No |
| FA-05 | Sesión inválida o expirada | UI-LOGIN (objeto) + Empleado—UI-LOGIN—ValidarSesion | Sí |
| FA-06 | Facial rechazada (<<extend>> CU-FIC-013) | VerificarIdentidadFacial → UI-FIC-FACE (reintento) | No |

> Rojo = camino alternativo; la etiqueta de cada conexión roja lleva el ID del CU. Cuando varios FA comparten el mismo par de objetos, la etiqueta los lista juntos (`FA-xx · FA-yy`). Para los rechazos HTTP (400/403/501) el CU no nombra pantalla: la conexión va hacia la pantalla del caso de uso (supuesto de modelado).
> Los controles de validación satélite (`CU-FIC-010 Validar asignación a sede · CU-FIC-011 Validar transición de entrada`) no están como objeto en este diagrama; el rechazo se representa con la conexión roja del control principal.


---

## Include facial (CU-FACE-001)

En UI: facial **antes** de llamar a la API (tras capturar GPS en dispositivo).  
En servidor (Chain): face token → sin entrada abierta → GPS → persistir.  
Rama FA-06: identidad rechazada → reintento en UI-FIC-FACE.

---

## Trazabilidad PDR

| Desde | Hacia |
|-------|-------|
| REQ-FUN-020…027, 070 | CU-FIC-001 |
| CU-FIC-001 + D-DOM-FIC-001 | D-ROB-FIC-001 |
| UI-FIC-* | [`prototipo_gui.md`](../05_prototipos/prototipo_gui.md) |
| D-ROB-FIC-001 | D-SEC-FIC-001 ✅ [`d_sec_fic_001_registrar_check_in.md`](../05_cdr/d_sec_fic_001_registrar_check_in.md) |

---

## Checklist ICONIX (robustez)

- [x] Texto CU alineado con mensajes del diagrama
- [x] Boundaries = pantallas del prototipo
- [x] Controls = verbos del CU
- [x] Entities = DOM FIC-001 (incl. Legajo)
- [x] Caminos alternativos en rojo (un camino por cada FA/EX del CU)
- [x] Includes: AUTH-001, GPS-001, FACE-001 como controls
- [ ] Revisión con usuario/cliente (Milestone 2)
