# CU-KIO-001 — Administrar kiosco de sede

## Nombre

**Generar, listar y revocar dispositivos kiosco por sede**

## Objetivo

El **Dueño** **habilita** una tablet compartida para fichar en una **Sede**: genera un código de emparejamiento de corta duración, consulta dispositivos y puede **revocar** un kiosco ya vinculado.

## Actores

| Actor | Participación |
|-------|---------------|
| **Dueño** | Genera código, lista y revoca **DispositivoKiosco**. |
| **Sistema SiCheck** | Persiste pairing, token hasheado y estado activo. |

## Disparador

El caso de uso comienza cuando el **Dueño** abre **Kioscos** de una **Sede** y presiona **Generar código**, **Listar** o **Revocar**.

## Pre-condición

- Sesión owner (`CU-AUTH-001`).
- Existe **Sede** activa de una **Empresa** del Dueño.

## Post-condición

- Existe un **DispositivoKiosco** con código pendiente **o** queda revocado (sin token, `activo=false`).
- La tablet puede completar `CU-KIO-002` con el código (si aún no expiró / no fue usado).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-CFG-KIOSCO** | Pestaña Configuración → Kiosco: sede, nombre, código grande, lista de dispositivos, revocar. |

## Entidades de dominio

`DispositivoKiosco`, `Sede`, `Empresa`, `Usuario`

---

## Pasos trascendentes (camino feliz — generar código)

1. El Dueño **abre** **UI-CFG-KIOSCO**.
2. El Sistema **ejecuta** `CU-AUTH-001`.
3. El Dueño **elige** **Sede** y **nombre** del kiosco.
4. El Dueño **presiona** *Generar código de emparejamiento*.
5. El Sistema **crea** **DispositivoKiosco** con código de 6 dígitos y expiración (~30 min).
6. El Sistema **muestra** el código en **UI-CFG-KIOSCO** con instrucción de abrir `/kiosk` en la tablet.

---

## Caminos alternativos

### FA-01 — Listar dispositivos de la sede

1. El Dueño **elige** **Sede**.
2. El Sistema **lista** **DispositivoKiosco** (vinculado / código pendiente / revocado, último visto).

### FA-02 — Revocar kiosco

1. El Dueño **presiona** *Revocar*.
2. El Sistema **invalida** el token del dispositivo y marca `activo=false`.
3. La tablet deja de poder fichar (`CU-KIO-002` → 401).

### EX-01 — Código expirado / ya usado

1. Si la tablet intenta emparejar tarde, el Sistema **rechaza** en `CU-KIO-002`.
2. El Dueño **genera** un código nuevo.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-KIO-001 | El código de emparejamiento es de un solo uso y tiene TTL corto (~30 min). |
| RN-KIO-002 | El token de dispositivo se almacena hasheado; la tablet guarda el token en claro localmente. |
| RN-KIO-003 | Revocar invalida de inmediato la sesión de kiosco. |

## Trazabilidad

REQ-FUN-072 · UI-CFG-KIOSCO · app `OwnerConfiguration` (sección Kiosco) · API `/management/kiosk/devices*` · migración `015_kiosk_devices.sql`
