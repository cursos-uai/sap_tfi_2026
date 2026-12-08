# D-SEC-FIC-001 — Diagrama de secuencia (CDR)

> **CU:** [CU-FIC-001 — Registrar check-in](../03_casos_uso/cu_fic_001_registrar_check_in.md)  
> **Diagrama:** [`d_sec_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_sec_fic_001_registrar_check_in.puml)  
> **Deriva de:** [D-ROB-FIC-001](../04_pdr/d_rob_fic_001_registrar_check_in.md)

---

## Objetivo del diagrama

Ordenar en el tiempo los mensajes del análisis de robustez (ICONIX — Milestone 3 / CDR).

**Mismos objetos que D-ROB-FIC-001:**

- **Boundaries** — `UI-FIC-FICHADA`, `UI-FIC-CHECKIN`, `UI-FIC-FACE`, `UI-FIC-ERROR-RADIO`, `UI-LOGIN`
- **Controls** — `ValidarSesion`, `ListarSedesAsignadas`, `VerificarIdentidadFacial`, `RegistrarCheckIn`, `ValidarUbicacionGPS`
- **Entities** — `Usuario`, `Legajo`, `AsignacionSede`, `Sede`, `Fichada`

Reglas aplicadas:

- Actor solo habla con boundaries.
- Entities solo son invocadas por controls.
- Mensajes en **voz activa**, numeración alineada al ROB.
- **Orden UI:** GPS dispositivo → facial → API. **Chain server:** asignación → face → sin entrada abierta → GPS → persistir.

---

## Estructura del diagrama

| Sección | Contenido |
|---------|-----------|
| **Apertura** | Pasos 1–12: sesión, Legajo/sedes, selección, Check-in |
| **Check-in** | 13…: GPS OK → FACE → RegistrarCheckIn (Chain) → Fichada |

Los `alt` reflejan FA-01…FA-06 del CU.

---

## Camino feliz (mensajes)

1–4. Empleado **abre** UI-FIC-FICHADA · ValidarSesion **autoriza**  
5–10. ListarSedesAsignadas **obtiene** Usuario → Legajo → AsignacionSede → Sedes → **muestra**  
11–12. Empleado **selecciona** sede y **presiona** UI-FIC-CHECKIN  
13. VerificarIdentidadFacial en UI-FIC-FACE (**include** CU-FACE-001)  
14. UI **envía** sede + GPS + token facial a RegistrarCheckIn  
15–19. Chain: sesión · Legajo · asignación · sin entrada abierta  
20–22. ValidarUbicacionGPS (**include** CU-GPS-001)  
23–25. **crea** Fichada → UI **muestra** jornada en curso  

---

## Caminos alternativos

| Condición | FA | Mensaje / boundary |
|-----------|-----|-------------------|
| permiso GPS denegado | FA-01 | → UI-FIC-FICHADA |
| fuera de radio | FA-02 | → UI-FIC-ERROR-RADIO |
| check_in ya abierto | FA-03 | → UI-FIC-FICHADA (400) |
| sin AsignacionSede | FA-04 | → UI-FIC-FICHADA (403) |
| token inválido | FA-05 | ValidarSesion → UI-LOGIN |
| identidad rechazada | FA-06 | → UI-FIC-FACE (reintento) |

Solo **GPS OK + identidad confirmada + Chain OK** crea la **Fichada**.

---

## Trazabilidad CDR

| Desde | Hacia |
|-------|-------|
| D-ROB-FIC-001 | D-SEC-FIC-001 |
| CU-FIC-001 + D-DOM-FIC-001 | D-SEC-FIC-001 |
| D-SEC-FIC-001 | [D-CLA-FIC-001](./d_cla_fic_001_registrar_check_in.md) ✅ |
| D-SEC-FIC-001 | TEST-FIC-001 ✅ |

---

## Checklist ICONIX (secuencia)

- [x] Mismos boundaries / controls / entities que el ROB (incl. CHECKIN + Legajo)
- [x] Orden UI alineado al CU (GPS → FACE → API)
- [x] Includes AUTH / GPS / FACE visibles
- [x] FA-01…FA-06 representados
- [ ] Revisión con usuario/cliente (Milestone 3)
- [x] Diagrama de clases asociado ([D-CLA-FIC-001](./d_cla_fic_001_registrar_check_in.md))
