# D-CLA-FIC-002 — Diagrama de clases (CDR)

> **CU:** [CU-FIC-002](../03_casos_uso/cu_fic_002_registrar_check_out.md) · **Deriva de:** [D-SEC-FIC-002](./d_sec_fic_002_registrar_check_out.md)  
> **Diagrama:** [`d_cla_fic_002_registrar_check_out.puml`](../../diagrams/plantuml/d_cla_fic_002_registrar_check_out.puml)

**Attrs privados (-) + ops públicas (+).** Parnas: [nota](./07_nota_parnas_ocultamiento.md). Mismos objetos que ROB/SEC: `UI-FIC-FICHADA` · `UI-FIC-CHECKOUT` · `UI-FIC-ERROR-RADIO` · `UI-LOGIN` · ValidarSesion · RegistrarCheckOut · ValidarUbicacionGPS · Usuario · AsignacionSede · Sede · Fichada · **Jornada**.  
Chain handlers → [D-PAT-FIC-002](./d_pat_fic_002_cadena_checkout.md).

**Firmas:** cada operación se escribe `operación(parámetros) : retorno`. Los parámetros se copian de los mensajes del D-SEC (en la SEC van los valores reales; en la CLA, el nombre formal, p. ej. `tieneRol(employee)` → `tieneRol(rol)`). El retorno sale de las flechas de retorno de la SEC; `void` si la operación no devuelve nada.

## Módulo de cada clase

> **Módulo = archivo del código donde está implementada la clase** (rutas relativas a `backend/app` o `frontend/src`). En las `<<entity>>` se agrega también el nombre de la clase en el código. Un control que orquesta un pedido figura en su router; una pieza reutilizable (estrategia, command, servicio) figura en su servicio.

| Clase | Estereotipo | Módulo | Clase en el código |
|-------|-------------|--------|--------------------|
| **UI-FIC-FICHADA** | boundary | `components/FactoryAttendance.js` | — |
| **UI-FIC-CHECKOUT** | boundary | `components/FactoryAttendance.js` | — |
| **UI-FIC-ERROR-RADIO** | boundary | `components/FactoryAttendance.js` | — |
| **UI-LOGIN** | boundary | `components/Login.js` | — |
| **ValidarSesion** | control | `auth.py` | — |
| **RegistrarCheckOut** | control | `routers/attendance.py` | — |
| **ValidarUbicacionGPS** | control | `services/geolocation.py` | — |
| **Usuario** | entity | `models.py` | `User` |
| **AsignacionSede** | entity | `models.py` | `FactoryEmployee` |
| **Sede** | entity | `models.py` | `Factory` |
| **Fichada** | entity | `models.py` | `TimePunch` |
| **Jornada** | entity | `schemas.py` | `PunchSessionOut` (derivada de `TimePunch`) |

## Ocultamiento (Parnas)

| Clase | Secreto / decisión oculta | Interfaz visible |
|-------|---------------------------|------------------|
| ValidarUbicacionGPS | Haversine, umbrales | `+ validar(GPS, sede)` |
| RegistrarCheckOut | Chain, HTTP, SQL | `+ registrar(sede, GPS)` |
| Fichada / Jornada | persistencia / composición | attrs `-` + `+ crear` / `+ cerrar` |

