# Nota de estudio — Parnas y ocultamiento de información

> **Estado:** criterio aplicado en los D-CLA (CDR).  
> **Fecha:** 2026-12-17 (actualizado: attrs privados en entidades)  
> **Autor de referencia:** David L. Parnas

---

## Idea central

**Information hiding (ocultamiento de información):** cada módulo/clase expone una interfaz estable y **esconde** decisiones de diseño internas (algoritmo, formato de datos, proveedor externo). Así se puede cambiar el interior sin romper a quien lo usa.

En OO se relaciona con **encapsulamiento** (atributos no públicos + operaciones con significado de dominio).

Paper clásico (referencia): Parnas, *On the Criteria To Be Used in Decomposing Systems into Modules* (1972).

---

## Criterios adoptados en SiCheck (diagramas de clases)

### Criterio de Parnas — qué se pone y qué se oculta

Una clase existe porque **esconde una decisión de diseño que puede cambiar**. Para cada clase del D-CLA se responde: *¿qué decisión oculta y cuál es la interfaz estable?* (ver tabla de abajo). Si no oculta nada, no justifica ser clase ni tener operaciones públicas.

| Se ve en el diagrama (interfaz) | Queda oculto (detalle interno) |
|---------------------------------|--------------------------------|
| Operaciones **públicas (+)** con verbos del dominio (= mensajes del SEC) | Algoritmos (Haversine), proveedores (Rekognition, OpenAI, ARCA), JWT/bcrypt, SQL y tablas, orden interno de la cadena |
| **Atributos privados (-)** tipados en las `<<entity>>` (dato del CU, no interfaz) | Cómo se persisten esos campos (ORM, nombres de columna, índices) |
| Nombre de la clase y su **módulo** (archivo del código); en las `<<entity>>`, también la clase del código | Getters/setters y operaciones que nadie invoca en el SEC |

**Módulo** = archivo del código donde está implementada la clase (en Parnas, la unidad que esconde un secreto). Ejemplo: `<<control>> RegistrarCheckIn` en `routers/attendance.py`; `<<entity>> Fichada` es `TimePunch` en `models.py`.

Reglas de aplicación:

1. La `<<boundary>>` no conoce Haversine, JWT, Rekognition ni la base de datos.
2. La `<<entity>>` muestra attrs privados (-) del CU y ops de consulta/regla; **esconde** la persistencia (SQL/ORM).
3. El `<<control>>` expone **qué** hace el caso de uso; el **cómo** (patrón Strategy/Adapter/Command/Chain, proveedor) queda detrás.
4. Cambiar un proveedor o una fórmula **no** debe cambiar las firmas públicas del diagrama.
5. No se agregan getters/setters: el acceso es por operaciones de dominio.

### Criterio de cantidad de operaciones

No se fija un número: **las operaciones salen de los mensajes del D-SEC**.

- Una clase tiene **una operación por cada mensaje del SEC que recibe**, con nombre de verbo de dominio.
- Mensajes que expresan la misma intención se agrupan en una sola operación.
- No se agregan getters/setters, operaciones privadas ni operaciones que ningún mensaje del SEC invoque.
- **Las entidades no llevan nombres "validar"**; las decisiones las toman los handlers de la cadena (Chain) o las reglas del control.
- Los controles que son cliente de un patrón (p. ej. `RegistrarCheckIn` con la cadena) quedan con pocas operaciones: lo que cuenta es el mensaje que reciben.

---

## Cómo mirarlo en SiCheck (CU-FIC-001)

Al estudiar [D-CLA-FIC-001](./d_cla_fic_001_registrar_check_in.md) / el `.puml`:

| Clase / control | ¿Qué oculta? | Interfaz que se ve |
|-----------------|--------------|--------------------|
| `ValidarUbicacionGPS` | Haversine, unidades, umbrales | `+ validar(GPS, sede) : (Booleano, Decimal)` |
| `VerificarIdentidadFacial` | AWS Rekognition, umbrales, storage | `+ verificarOEnrolar() : tokenFacial` |
| `ValidarSesion` | JWT, bcrypt, claims | `+ validarSesion() : accesoAutorizado` |
| `RegistrarCheckIn` | armado de la cadena, HTTP, SQL | `+ registrar(sede, GPS, tokenFacial) : Fichada` |
| `Sede` | tabla `sites`, nombres de columna | attrs `- latitud/- longitud/- radioMetros` + `+ leerGeocerca()` |
| `Fichada` | tabla `time_punches`, IDs internos | attrs `- tipo/- momento/...` + `+ crear(tipo)`, `+ ultimaFichada()` |

Señal de **poco** ocultamiento: clase llena de get/set sin reglas, attrs públicos (`+`), o que el boundary conozca detalles de DB/GPS/AWS.

---

## Relación con ICONIX

ICONIX no exige citar a Parnas. El principio ayuda a **leer** el diagrama de clases:

- Los **mensajes del SEC** → operaciones públicas (contrato).
- Los **atributos privados** → dato encapsulado del CU.
- Lo que **no** está en el diagrama (SQL, SDK, fórmulas) → detalle oculto detrás del control/entity.

---

## Checklist rápido al estudiar

- [ ] ¿Cada `<<control>>` tiene solo las operaciones que reciben un mensaje en el SEC?
- [ ] ¿Las `<<entity>>` tienen attrs `-` tipados y ops de dominio (sin get/set ni `validar*`)?
- [ ] ¿Los `<<boundary>>` no conocen Haversine / JWT / Rekognition?
- [ ] ¿Un cambio interno (otro proveedor facial) rompería firmas públicas del D-CLA? (idealmente no)

---

## Ver también

- [D-CLA-FIC-001](./d_cla_fic_001_registrar_check_in.md)
- [D-SEC-FIC-001](./d_sec_fic_001_registrar_check_in.md)
- Nota RRR (otra cola de estudio): [clasificación req. del usuario](../01_requerimientos/06_nota_clasificacion_usuario.md)
