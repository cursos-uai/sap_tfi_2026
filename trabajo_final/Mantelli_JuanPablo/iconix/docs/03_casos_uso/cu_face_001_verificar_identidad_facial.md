# CU-FACE-001 — Verificar identidad facial

## Nombre

**Verificar identidad facial (y enrolar en primer login)**

## Objetivo

El **Empleado** **confirma** su identidad comparando rostro en cámara con foto enrolada (1:1) en cada check-in (móvil o kiosco). El **enrolamiento** de la foto de referencia ocurre en el **primer login** (gate obligatorio), no en el kiosco anónimo.

## Actores

| Actor | Participación |
|-------|---------------|
| **Empleado** | Presenta rostro a cámara frontal. |
| **Sistema SiCheck** | Captura, enrola (login) o compara 1:1 y autoriza o rechaza. |
| **Servicio de reconocimiento facial** | Ejecuta detección / comparación biométrica (actor secundario). |

## Disparador

El caso de uso comienza cuando el flujo de fichada (check-in) —o el primer login, en modo enrolar— solicita la verificación facial y la cámara captura el rostro del **Empleado**.

## Pre-condición

### Modo verify (check-in móvil / kiosco)

- Flujo de fichada validó geocerca (móvil) o está por emitir token facial (kiosco).
- El Empleado otorgó permiso de cámara.
- El **Usuario** **ya tiene** foto enrolada.
- El servicio facial (AWS) está configurado.

### Modo enrol (primer login)

- `CU-AUTH-002` completó login de un **Empleado**.
- Facial configurado y el **Usuario** aún no tiene foto enrolada.

## Post-condición

- **Verify OK** → token de verificación corto; el CU de fichada (`CU-FIC-001` o `CU-KIO-002`) puede persistir la **Fichada**.
- **Enrol OK** → el **Usuario** queda con foto de referencia; puede usar app y kiosco.
- Rechazo / fallo → no se crea **Fichada** (verify) o no se libera el gate de login (enrol).

## Boundaries

| ID | Elemento |
|----|----------|
| **UI-FIC-FACE** | Cámara, óvalo guía, captura (enrol o verify). En enrol obligatorio no hay cerrar/cancelar. |
| **UI-FIC-CHECKIN** / **UI-KIO-FICHADA** | Disparan verify. |
| **UI-LOGIN** → dashboard | Tras login, gate de enrol si corresponde. |

## Entidades de dominio

`Usuario` (foto enrolada / fecha de enrolamiento), `Legajo`, `Fichada`

---

## Pasos trascendentes (camino feliz — verify ya enrolado)

1. El Sistema **muestra** **UI-FIC-FACE** en modo verificación.
2. El Empleado **centra** el rostro en el óvalo guía.
3. El Empleado **captura** un frame de cámara frontal.
4. El Sistema **compara** el rostro con la foto enrolada del **Usuario** (1:1).
5. El Sistema **acepta** si el score ≥ umbral configurado.
6. El Sistema **emite** un token de verificación de corta duración.
7. El CU de fichada **continúa** creando la **Fichada**.

---

## Caminos alternativos

### FA-01 — Primer login (enrolamiento obligatorio)

1. Tras `CU-AUTH-002`, el Sistema **detecta** empleado sin foto enrolada (y facial configurado).
2. El Sistema **muestra** **UI-FIC-FACE** en modo enrolamiento obligatorio (*Registrá tu rostro*), con el **aviso de uso de la foto** (finalidad, almacenamiento y comparación en AWS Rekognition, derechos).
3. El Empleado **acepta** el aviso (casilla obligatoria) y **captura** una foto frontal.
4. El Sistema **valida** calidad y **persiste** la foto de referencia del **Usuario**, junto con la **fecha y la versión** del aviso aceptado.
5. El Sistema **libera** el acceso al dashboard / fichada / kiosco futuro.

> El kiosco **no** ofrece FA-01: si no hay enrolamiento, `CU-KIO-002` rechaza y pide login en SiCheck.

### EX-01 — No coincide

1. El Sistema **rechaza** la verificación.
2. El Sistema **no crea** la **Fichada**.
3. El Sistema **ofrece** reintento en **UI-FIC-FACE**.

### EX-02 — Cámara / servicio no disponible

1. El Sistema **informa** el error en **UI-FIC-FACE**.
2. El Sistema **no crea** la **Fichada** (o no completa el gate de enrol).

---

## Reglas de negocio

| ID | Regla |
|----|-------|
| RN-FACE-001 | Todo check-in (móvil o kiosco) exige verificación facial exitosa (**RN-008**). |
| RN-FACE-002 | El check-out en **móvil** no exige facial; en **kiosco** sí (terminal compartida) (**RN-008**). |
| RN-FACE-003 | Sin foto enrolada, el **primer login** del empleado exige enrolamiento (si facial está configurado) (**RN-008**). |
| RN-FACE-004 | Umbral de coincidencia configurable (ej. ≥ 97 %). |
| RN-FACE-005 | El kiosco solo verifica; no enrola. |
| RN-FACE-006 | El enrolamiento exige que el Empleado acepte el aviso de uso de la foto (Ley 25.326). Sin aceptación el Sistema rechaza el enrolamiento y no guarda la foto; con aceptación registra fecha y versión del aviso (REQ-NFUN-007). Los empleados enrolados antes de este aviso no tienen aceptación registrada. |

---

## Relaciones

| Relación | CU |
|----------|-----|
| **<<include>>** desde | `CU-FIC-001`, `CU-KIO-002` (verify) |
| **<<extend>>** / gate tras | `CU-AUTH-002` (enrol primer login) |

## Trazabilidad

REQ-FUN-070, 071 · UI-FIC-FACE · `FaceCaptureModal` / `FaceEnrollGate` · D-ROB-FACE-001 ⏳ · D-PAT-FIC-001 ✅
