# CU-AUTH-002 — Iniciar sesión

## Nombre

**Iniciar sesión con email y contraseña**

## Objetivo

El **Usuario** (Dueño, Supervisor o Empleado) **accede** al sistema autenticándose y obtiene un token de sesión.

## Actores

| Actor | Participación |
|-------|---------------|
| **Usuario** | Ingresa credenciales. |
| **Sistema SiCheck** | Valida credenciales, emite token y registra **DispositivoConfianza**. |

## Disparador

El caso de uso comienza cuando el **Usuario** presiona **Ingresar** en la pantalla de login con su email y contraseña.

## Pre-condición

- Existe un **Usuario** registrado con email y contraseña hasheada.
- El cliente tiene conectividad con la API.

## Post-condición

- El **Usuario** recibe `access_token` JWT y datos básicos (id, email, name, role, `face_enrolled`).
- Existe o se actualiza un **DispositivoConfianza** con fingerprint, user-agent e IP.
- **UI-LOGIN** redirige a la pantalla principal según rol.
- Si el rol es Empleado, facial está configurado y `face_enrolled=false`, el Sistema **bloquea** el uso de la app hasta completar enrolamiento (`CU-FACE-001` FA-01 / **UI-FIC-FACE** obligatorio).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-LOGIN** | Formulario email, contraseña, botón **Entrar**. |

## Entidades de dominio

`Usuario`, `DispositivoConfianza`

---

## Pasos trascendentes (camino feliz)

1. El **Usuario** **abre** **UI-LOGIN**.
2. El **Usuario** **ingresa** email y contraseña.
3. El **Usuario** **presiona** botón **Entrar**.
4. El Sistema **recibe** credenciales en `POST /auth/login`.
5. El Sistema **busca** el **Usuario** por email.
6. El Sistema **verifica** la contraseña contra el hash almacenado.
7. El Sistema **genera** token JWT con `sub`, `role` y `name`.
8. El Sistema **registra** o **actualiza** **DispositivoConfianza** (device_id, user-agent, IP, login_count).
9. El Sistema **devuelve** token y perfil del **Usuario** (incluye `face_enrolled`).
10. El cliente **almacena** el token y **navega** a la pantalla según rol.
11. Si aplica gate facial, el Sistema **muestra** **UI-FIC-FACE** en modo enrol obligatorio hasta éxito (`CU-FACE-001`).

---

## Caminos alternativos y excepciones

### FA-01 — Empleado sin rostro enrolado (facial configurado)

1. El login **completa** con token válido.
2. El Sistema **detecta** `face_enrolled=false`.
3. El Sistema **muestra** enrolamiento obligatorio; no se puede cerrar el modal.
4. Tras enrol OK, el Empleado **usa** fichada móvil y/o kiosco.

### EX-01 — Credenciales incorrectas

1. El Sistema **no verifica** la contraseña.
2. El Sistema **muestra** en **UI-LOGIN** mensaje *"Email o contraseña incorrectos"*.
3. El Sistema **no emite** token.

### EX-02 — Fallo al registrar dispositivo

1. El Sistema **emite** token correctamente.
2. El registro de **DispositivoConfianza** **falla** (best-effort).
3. El login **continúa**; el error se registra en log.

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-AUTH-003 | Las contraseñas nunca se almacenan en texto plano. |
| RN-AUTH-004 | El registro de **DispositivoConfianza** es best-effort y no bloquea el login. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<precedes>>** | CU-AUTH-001 en operaciones posteriores. |
| **<<include>>** | Registro de dispositivo (REQ-FUN-003) como sub-flujo del paso 8. |

## Trazabilidad

REQ-FUN-001, REQ-FUN-003 · UI-LOGIN · D-ROB-AUTH-002 ⏳
