# D-CLA-FIC-001 — Diagrama de clases (CDR)

> **CU:** [CU-FIC-001](../03_casos_uso/cu_fic_001_registrar_check_in.md)  
> **Diagrama:** [`d_cla_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_cla_fic_001_registrar_check_in.puml)  
> **Deriva de:** [D-SEC-FIC-001](./d_sec_fic_001_registrar_check_in.md)

---

## Objetivo

Estático del diseño del check-in: mismas clases que el SEC/ROB.  
**Atributos privados (-)** en entidades · **operaciones públicas (+)** (= mensajes de la secuencia) · relaciones.  
Parnas: attrs y algoritmos quedan encapsulados; la interfaz son las ops del SEC (ver [nota Parnas](./07_nota_parnas_ocultamiento.md)).

---

## Clases por estereotipo

### Boundaries — pantallas prototipo

`UI-FIC-FICHADA` · `UI-FIC-CHECKIN` · `UI-FIC-FACE` · `UI-FIC-ERROR-RADIO` · `UI-LOGIN`

### Controls — verbos del CU

`ValidarSesion` · `ListarSedesAsignadas` · `VerificarIdentidadFacial` · `RegistrarCheckIn` · `ValidarUbicacionGPS`

### Entities — DOM FIC-001

`Usuario` · `Legajo` · `AsignacionSede` · `Sede` · `Fichada`

---

## Relaciones

| Tipo | Ejemplo |
|------|---------|
| Uso | `UI-FIC-FICHADA` → LIST / AUTH; `UI-FIC-CHECKIN` → FACE; FACE → `RegistrarCheckIn` |
| Include | `RegistrarCheckIn` → AUTH · GPS |
| Dominio | Legajo → Usuario (asociación); Legajo *-- AsignacionSede — Sede; AsignacionSede *-- Fichada |

---

## Módulo de cada clase

> **Módulo = archivo del código donde está implementada la clase** (rutas relativas a `backend/app` o `frontend/src`). En las `<<entity>>` se agrega también el nombre de la clase en el código. Un control que orquesta un pedido figura en su router; una pieza reutilizable (estrategia, command, servicio) figura en su servicio.

| Clase | Estereotipo | Módulo | Clase en el código |
|-------|-------------|--------|--------------------|
| **UI-FIC-FICHADA** | boundary | `components/FactoryAttendance.js` | — |
| **UI-FIC-CHECKIN** | boundary | `components/FactoryAttendance.js` | — |
| **UI-FIC-FACE** | boundary | `components/FaceCaptureModal.js` | — |
| **UI-FIC-ERROR-RADIO** | boundary | `components/FactoryAttendance.js` | — |
| **UI-LOGIN** | boundary | `components/Login.js` | — |
| **ValidarSesion** | control | `auth.py` | — |
| **ListarSedesAsignadas** | control | `routers/attendance.py` | — |
| **VerificarIdentidadFacial** | control | `routers/face.py` | — |
| **RegistrarCheckIn** | control | `routers/attendance.py` | — |
| **ValidarUbicacionGPS** | control | `services/geolocation.py` | — |
| **Usuario** | entity | `models.py` | `User` |
| **Legajo** | entity | `models.py` | `CompanyEmployee` |
| **AsignacionSede** | entity | `models.py` | `FactoryEmployee` |
| **Sede** | entity | `models.py` | `Factory` |
| **Fichada** | entity | `models.py` | `TimePunch` |

## Ocultamiento (Parnas) — FIC-001

| Clase | Secreto / decisión oculta | Interfaz visible |
|-------|---------------------------|------------------|
| ValidarUbicacionGPS | Haversine, umbrales | `+ validar(GPS, sede)` |
| VerificarIdentidadFacial | Rekognition, storage | `+ verificarOEnrolar()` |
| ValidarSesion | JWT / bcrypt | `+ validarSesion()` |
| RegistrarCheckIn | Chain, HTTP, SQL | `+ registrar(...)` |
| Sede | tabla `sites` | attrs `- latitud/- longitud/- radioMetros` + `+ leerGeocerca()` |
| Fichada | tabla `time_punches` | attrs `- tipo/- momento/...` + `+ crear` / `+ ultimaFichada` |

## Checklist

- [x] Mismos objetos que ROB / SEC (incl. CHECKIN + Legajo)
- [x] **Atributos privados (-)** en entidades + ops públicas (+)
- [x] Ocultamiento Parnas (attrs / proveedores / SQL no son interfaz)
- [x] Operaciones = mensajes SEC (voz activa)
- [x] Estereotipos boundary / control / entity
- [x] Firmas = `operación(parámetros) : retorno`: los parámetros se copian de los mensajes del D-SEC (en la SEC van los valores reales; en la CLA, el nombre formal, p. ej. `tieneRol(employee)` → `tieneRol(rol)`)
- [ ] Revisión Milestone 3
- [x] TEST-FIC-001

**Cadena:** `CU-FIC-001 → DOM → UI → ROB → SEC → CLA → PAT → TEST`
