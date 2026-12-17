# D-PAT-FIC-001 — AdaptadorIdentidadFacial

> **CU:** [CU-FIC-001](../03_casos_uso/cu_fic_001_registrar_check_in.md) / [CU-FACE-001](../03_casos_uso/cu_face_001_verificar_identidad_facial.md)  
> **Diagrama de roles:** [`d_pat_fic_001_adaptador_identidad_facial.puml`](../../diagrams/plantuml/d_pat_fic_001_adaptador_identidad_facial.puml)  
> **Secuencia del patrón:** [`d_pseq_fic_001_adapter_facial.puml`](../../diagrams/plantuml/d_pseq_fic_001_adapter_facial.puml)  
> **Estándar:** Cristiá (2015) · [índice patrones](./00_patrones_cristia.md)

---

## Documentación del patrón (formato cátedra)

```
Pattern AdaptadorIdentidadFacial based on Adapter because

Cambios previstos: i) el proveedor biométrico puede cambiar (hoy AWS
Rekognition + S3; mañana otro vendor o umbral); ii) el contrato de
verificación/enrolamiento que espera el dominio debe permanecer estable
frente a cambios de SDK, buckets o scores.

Funcionalidad: verificar o enrolar identidad antes de registrar la
Fichada (CU-FACE-001), devolviendo un token de verificación (tokenOk) o
el error FA-06.

Restricciones de diseño: el dominio de fichada (RegistrarCheckIn, la
Chain y la UI) no debe acoplarse al SDK boto3 ni a nombres de API de AWS
(ocultamiento / Parnas).

where
    Client                  is VerificarIdentidadFacial (routers/face.py: POST /attendance/face/enroll y /verify)
    Target                  is el contrato implícito del dominio (las funciones públicas del módulo: compare_with_enrollment, upload_enrollment, ...)
    Adapter                 is face_rekognition (módulo services/face_rekognition.py)
    Adaptee                 is AWS Rekognition (compare_faces / detect_faces)
    Adaptee                 is Amazon S3 (put_object: foto de referencia del enrolamiento)
    Request()               is compare_with_enrollment(...)
    Request()               is upload_enrollment(...)
    Request()               is assert_single_frontal_face(...)

comments
El Client es el router face.py: es quien llama a face_rekognition, y
quien emite el token de verificación (JWT corto) cuando la cara coincide.

El Target es implícito: el código no declara una clase o interfaz
IdentidadFacial; el contrato son las funciones públicas del módulo
face_rekognition, que ocultan boto3, los buckets y los scores. Es un
Adapter a nivel de módulo (Python no exige la interfaz explícita).

VerificarFaceHandler (eslabón de la Chain del check-in) NO usa el
Adapter ni llama a Rekognition: solo verifica el token que emitió face.py
(ctx.face_token_verifier = verify_face_token). Por eso no figura como
Client ni como Adapter.

Si cambia el proveedor, se reemplaza el módulo face_rekognition; el
router, la SEC/CLA y el CU de fichada no se reescriben.

Verificación de completitud (Gamma et al., Adapter): Client, Target
(implícito), Adapter, Adaptee y Request() están mapeados.
```

---

## Diagrama y código

| | |
|--|--|
| **Diagrama de roles** | [`d_pat_fic_001_adaptador_identidad_facial.svg`](../../diagrams/plantuml/d_pat_fic_001_adaptador_identidad_facial.svg) |
| **Secuencia del patrón** | [`d_pseq_fic_001_adapter_facial.svg`](../../diagrams/plantuml/d_pseq_fic_001_adapter_facial.svg) |
| **Código** | `backend/app/services/face_rekognition.py` · `backend/app/routers/face.py` |
| **Alineado a** | [D-CLA-FIC-001](./d_cla_fic_001_registrar_check_in.md) · [D-SEC-FIC-001](./d_sec_fic_001_registrar_check_in.md) |

## Secuencia del patrón

![Secuencia del Adapter facial](../../diagrams/plantuml/d_pseq_fic_001_adapter_facial.svg)

Fase A: el dispositivo llama a `face.py`, que usa `face_rekognition` para hablar con AWS y emite el token. Fase B: en el check-in, la Chain solo verifica ese token mediante `VerificarFaceHandler`.

## Alternativas, beneficios y costos

### Alternativas consideradas

| Alternativa | Por qué no |
|-------------|------------|
| Llamar Rekognition desde `RegistrarCheckIn` | Alto acoplamiento; rompe ocultamiento |
| Strategy de “proveedores” sin Target estable | Más complejo de lo necesario con un solo proveedor actual |
| Facade sobre todo el check-in | Otro patrón; acá el problema es **integrar API externa** |
| Clase `AdaptadorRekognition` + interfaz `IdentidadFacial` explícitas | Más fiel al diagrama clásico, pero hoy agrega código sin beneficio (un solo proveedor); el módulo cumple el mismo rol |

### Beneficios

- Cambiar de proveedor biométrico = reemplazar el Adapter; el dominio, la SEC y la CLA no se reescriben.
- boto3 / Rekognition quedan fuera de `RegistrarCheckIn`, de la cadena y de la UI.
- Los tests de la cadena de check-in no necesitan AWS: inyectan `face_token_verifier` y `face_aws_configured` en el contexto.

### Costos

- Una capa de traducción extra para un único proveedor hoy.
- El Target implícito puede quedar corto si otro vendor ofrece capacidades propias (liveness, múltiples caras).
- Hay que mantener alineados enrolamiento y verificación en el mismo contrato.

## Otro patrón en el mismo CU

El check-in también usa **Chain of Responsibility** (`build_checkin_chain`).  
Showcase oral del Chain: [D-PAT-FIC-002](./d_pat_fic_002_cadena_checkout.md).  
Este artefacto documenta solo el **Adapter** facial.

## Trazabilidad

`CU-FACE-001` / `CU-FIC-001` → D-ROB → D-SEC → D-CLA → **D-PAT-FIC-001** → `face_*`
