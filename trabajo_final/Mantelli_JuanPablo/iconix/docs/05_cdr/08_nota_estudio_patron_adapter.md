# Nota de estudio — Por qué Adapter (D-PAT-FIC-001)

> **Estado:** estudiar antes de la defensa / revisión CDR.  
> **Fecha:** 2026-10-13  
> **Ficha:** [D-PAT-FIC-001 — AdaptadorIdentidadFacial](./d_pat_fic_001_adaptador_identidad_facial.md)

---

## Qué tenés que poder explicar

1. **Qué problema** resolvía (sin patrón).  
2. **Por qué Adapter** y no Facade / Strategy / Singleton / Abstract Factory.  
3. **Beneficios** concretos en SiCheck.  
4. **Costos / trade-offs**.  
5. **Dónde se ve** en SEC, CLA y código.

---

## Por qué lo elegimos

| Pregunta | Respuesta corta |
|----------|-----------------|
| ¿Qué duele? | El check-in necesita facial, pero AWS habla otro idioma (SDK, S3, scores). |
| ¿Qué queremos ocultar? | Detalle del proveedor biométrico (Parnas / encapsulamiento). |
| ¿Quién es el cliente? | `face.py` (control `VerificarIdentidadFacial`): llama a `face_rekognition` y emite el token. `VerificarFaceHandler` solo verifica ese token. |
| ¿Por qué Adapter? | Hay una **API externa ya hecha** (Adaptee) que hay que **adaptar** a la interfaz del dominio (Target). |

---

## Por qué no otros

| Patrón | Por qué no (en este caso) |
|--------|---------------------------|
| Facade | Orquesta *varios* subsistemas detrás de una fachada; acá el foco es **traducir un API externo**, no solo simplificar el check-in entero. |
| Strategy | Intercambiar algoritmos *intercambiables* del mismo problema; hoy hay un solo proveedor facial. |
| Singleton | Una instancia global — no es el problema. |
| Abstract Factory | Familias de productos (cuentas, etc.) — no estamos fabricando tipos de fichada. |
| Factory Method | Crear un producto con subclases — el tema es integración, no creación polimórfica. |

---

## Beneficios (estudiar / decir en oral)

- **Bajo acoplamiento:** `RegistrarCheckIn` y la UI no conocen boto3 / Rekognition.  
- **Cambio de proveedor:** otro vendor → tocar Adapter, no el CU de fichada.  
- **Testeable:** los tests de la cadena inyectan `face_token_verifier` y `face_aws_configured`; no necesitan AWS real.  
- **Diagramas estables:** SEC/CLA hablan dominio (`VerificarIdentidadFacial`), no AWS.  
- Alineado a **ocultamiento de información** (Parnas).

## Costos

- Una capa más (indirection).  
- Hay que mantener el contrato Target ↔ Adapter.  
- Tests del Adapter necesitan dobles del Adaptee.

---

## Mapa mental rápido (where)

```
Client   face.py  (control VerificarIdentidadFacial)
   │
   ▼
Target   contrato implícito: funciones públicas de face_rekognition
   │
   ▼
Adapter  face_rekognition (módulo)
   │
   ▼
Adaptee  AWS Rekognition + S3

(VerificarFaceHandler solo verifica el token que emite face.py)
```

---

## Checklist antes de la defensa

- [ ] Explicar el cuadradito: pattern / based on / because / where  
- [ ] Señalar mensaje 20a del SEC (include facial)  
- [ ] Señalar control en D-CLA  
- [ ] Señalar archivos: `face_rekognition.py` (Adapter), `face.py` (Client)  
- [ ] Decir un beneficio + un costo  
- [ ] Decir por qué no Facade en *esta* ficha  

---

## Ver también

- [D-PAT-FIC-001](./d_pat_fic_001_adaptador_identidad_facial.md)  
- [Nota Parnas](./07_nota_parnas_ocultamiento.md)  
- Checklist curso: sección **Patrones de diseño** (CDR)
