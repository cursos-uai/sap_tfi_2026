# Plan de implementación del CU-002 de Drawy

El objetivo es interactuar con el agente Drawy desde un proyecto del MVP y dejar las propuestas de generación disponibles para revisión. El desarrollo se divide en cinco etapas sobre la rama `cu2-v2`, a partir del esquema `0005` de CU-001.

**Estado de la revisión.** Las etapas 1, 2 y 3 quedaron validadas. La implementación de la Etapa 4 queda disponible para revisión antes de iniciar la Etapa 5.

## Decisiones aprobadas

- **Historial compartido por proyecto.** Cualquier integrante autorizado del equipo puede crear, consultar y continuar conversaciones del proyecto. Conservá el creador de la conversación y el autor de cada mensaje de usuario. Identificá al agente por su rol. El flujo de la demo es secuencial, con acceso validado en cada operación.
- **Un crédito por turno exitoso.** El equipo tiene un saldo inicial configurable para la demo. El sistema confirma el mensaje del usuario, recupera el contexto, comprueba el saldo y llama al proveedor. Al finalizar, guarda respuesta, consumo y propuesta si existe, y descuenta un crédito en una transacción. Un fallo antes del cierre deja el mensaje del usuario y el saldo intactos. Usá transacciones cortas con el criterio del CU-001. Durante la llamada a IA, la conexión SQL queda libre.
- **Alcance técnico.** El MVP excluye sincronización en tiempo real, interacciones simultáneas sobre una misma conversación, reservas y vencimientos de créditos, tarifas por tokens y automatización de reintentos. Para un reenvío manual de un mensaje completado alcanza con recuperar la respuesta persistida vinculada a ese mensaje.
- **Propuestas.** Una por turno como máximo y varias por conversación. La herramienta prepara modelo, prompt y parámetros, vincula la propuesta al turno de la conversación y la devuelve al agente. La persistencia se confirma con el cierre del turno. El usuario la revisa en una tarjeta de solo lectura que se vuelve a mostrar al reabrir el historial. El catálogo incluye **Nano Banana 2** y **Nano Banana Pro** de Google, y **FLUX.2 Pro** de Black Forest Labs. La ejecución con fal.ai corresponde al CU-003.
- **Datos de demostración.** Usá documentos ya marcados como *Always on* y assets visuales precargados del proyecto. Permití seleccionar uno o varios assets y consultá sus datos mediante el proyecto autorizado. La administración de documentos y el alta, edición o generación de assets quedan fuera de CU-002.

## Cinco etapas de implementación

| Etapa | Entrega | Criterio de aceptación |
| --- | --- | --- |
| **1. Conversaciones e historial — CU-002-002** | Crear, listar y abrir conversaciones del proyecto desde el Canvas. Mostrar historial con autoría. | Un segundo integrante del mismo equipo abre la conversación del primero y ve los mensajes en orden. Una sesión ausente, una membresía inválida y un ID de otro proyecto se rechazan. El detalle técnico y los casos de prueba figuran abajo. |
| **2. Contexto para el turno — CU-002-003** | Completar el registro del mensaje del usuario e incorporar `RecuperarContexto`. Leer el contexto aprobado y el texto de `DocumentoReferencia` marcado como `siempre_en_contexto`. Preparar la entrada tipada para el agente. | Con datos controlados, comprobar que el mensaje queda confirmado antes de recuperar el contexto y que la entrada incluye solo documentos activos del proyecto. Verificar el recorrido sin documentos activos y el fallo de recuperación con el mensaje conservado. |
| **3. Chat progresivo y créditos — CU-002-001 y CU-002-004** | Incorporar `CtrProcesarSolicitud`, `CtrGestionarCreditos`, `RepositorioEquipo`, el registro del consumo y el Adapter de chat. Enviar por `POST` y leer el flujo NDJSON en el Canvas. | Observar fragmentos antes del éxito, un crédito descontado y un registro de consumo. Comprobar cero llamadas con saldo insuficiente. Ante fallo de IA o de persistencia previo al commit, verificar que el mensaje del usuario permanezca y el saldo siga intacto. Probar líneas NDJSON partidas, cierre sin confirmación de éxito, reintento manual y recuperación de una respuesta confirmada sin segundo cargo. |
| **4. Propuestas para revisión — CU-002-005** | Agregar `ModeloGeneracion`, `PropuestaGeneracion`, sus repositorios y la herramienta del agente. Usar el catálogo aprobado y definir identificador de modelo, prompt y parámetros admitidos por cada modelo para la futura ejecución. Mostrar la tarjeta en el historial. | Un pedido de imagen invoca la herramienta y la tarjeta reaparece al reabrir. Una consulta común sigue el flujo de texto. Rechazar modelos fuera del catálogo, parámetros inválidos y una segunda propuesta distinta en el mismo turno. Un fallo al persistir revierte la respuesta, la propuesta y el consumo. |
| **5. Referencias visuales — CU-002-006** | Agregar `Asset`, `RepositorioAsset` y `SelectorReferenciasVisuales`. Validar la selección antes del envío y al registrar el mensaje. Asociar las referencias al mensaje y pasarlas al agente. | Probar cero, una y varias referencias, además de IDs ausentes o de otro proyecto. Con un proveedor controlado, comprobar que llegan los recursos seleccionados y que los originales quedan intactos. |

En cada etapa ejecutá las regresiones correspondientes de CU-001. Para el cierre del CU-002, verificá el recorrido completo con PostgreSQL y un proveedor controlado. Después ensayá el chat con el proveedor real de conversación para la defensa.

## Etapa 1 — Conversaciones e historial

### Comportamiento esperado

1. Al abrir un proyecto desde el listado o después de confirmarlo, el Canvas carga las conversaciones del proyecto. Muestra carga, lista vacía o error con opción de reintentar.
2. **Nueva conversación** crea un registro con título inicial **Nueva conversación**, asociado al proyecto y al usuario de la sesión. Tras confirmarse el alta, se muestra seleccionado y con historial vacío.
3. Seleccionar una conversación recupera sus mensajes cronológicos. Cualquier integrante autorizado puede seleccionarla, aunque otra persona la haya creado. Cada mensaje de usuario conserva el identificador de su autor y cada respuesta se distingue por el rol de agente.
4. Al cambiar de proyecto, el panel carga sus conversaciones y descarta la selección anterior. Esta etapa usa mensajes de prueba ya persistidos para verificar el historial. El envío del usuario, la respuesta, los créditos, las propuestas y las referencias se incorporan en las etapas asignadas.

### Clases, firmas y responsabilidades

En React, las referencias a vistas y las operaciones de actualización se representan mediante estado, propiedades y callbacks.

| Estrato | Clase | Atributos, métodos y responsabilidades |
| --- | --- | --- |
| Presentación | `CtrPresentacionAgente` | Recibe `sesion` y `proyectoId`. Mantiene lista, detalle activo y estados de carga y error. `cargarHistorial()`, `gestionarNuevaConversacion()` y `gestionarSeleccionConversacion(conversacionId)` coordinan cliente HTTP y vistas. |
| Presentación | `HistorialConversaciones` | Recibe los resúmenes y el ID seleccionado. `onNuevaConversacion()` y `onSeleccionarConversacion(conversacionId)` delegan las acciones en la controladora. |
| Presentación | `InterfazConversacion` | Recibe el detalle seleccionado y muestra la conversación y sus mensajes. Distingue el historial vacío del error de carga. |
| Negocio | `CtrInteractuarAgente` | Comprueba pertenencia y acceso con la identidad derivada de la sesión y el ID del proyecto. Expone `obtener_conversaciones(...) -> list[ResumenConversacion]`, `iniciar_conversacion(...) -> Conversacion` y `seleccionar_conversacion(...) -> DetalleConversacion` y delega la gestión del historial. |
| Negocio | `CtrGestionarConversacion` | Coordina los repositorios de conversación y mensaje. Expone `obtener_conversaciones(proyecto_id)`, `crear_conversacion(proyecto_id, usuario_id)` y `recuperar_conversacion(proyecto_id, conversacion_id)`. `registrar_mensaje` se incorpora en la Etapa 2. |
| Negocio | `Conversacion` | `id`, `proyecto_id`, `creado_por_usuario_id`, `titulo`, `fecha_creacion` y `fecha_actualizacion`. `ResumenConversacion` y `DetalleConversacion` representan el listado y la apertura. |
| Negocio | `Mensaje` y `RolMensaje` | `id`, `conversacion_id`, `autor_usuario_id` opcional, `rol`, `contenido` y `fecha_creacion`. Los roles iniciales son `usuario` y `agente`. Los mensajes de usuario requieren autor. El rol identifica al agente. `autor_nombre` se obtiene de `usuarios` al leer el historial para identificar a cada integrante en la interfaz. |
| Infraestructura | `RepositorioConversacion` y `RepositorioMensaje` | `save(conversacion)`, `find_by_proyecto(proyecto_id)`, `get(proyecto_id, conversacion_id)` y `find_by_conversacion(conversacion_id)`. Se leen los mensajes después de localizar la conversación dentro del proyecto solicitado. |

### Reutilización y componentes técnicos

- **Acceso.** Reutilizá `requerir_equipo_activo`, `CtrValidarPertenencia` y `RepositorioProyecto.buscar_por_equipo`. El backend toma el usuario de la sesión, verifica el equipo de la ruta y resuelve la conversación dentro del proyecto autorizado.
- **Presentación.** Montá el chat en el `Canvas` que recibe el proyecto de `CtrPresentacionProyecto`. Reutilizá el estilo, el token Bearer y `fetch`. Agregá un router HTTP, DTO en `camelCase` y un cliente TypeScript alineado con OpenAPI.
- **Composición y transacción.** Usá el `AsyncEngine` existente y el criterio de repositorios con conexión compartida de `GestorTransaccionesProyecto`. Inyectá los repositorios concretos del chat en `app/main.py`. Confirmá la creación antes de devolver el `201`.

| Operación | Ruta propuesta | Resultado |
| --- | --- | --- |
| Listar | `GET /equipos/{equipoId}/proyectos/{proyectoId}/conversaciones` | `200` con resúmenes del proyecto, incluida una lista vacía. |
| Crear | `POST /equipos/{equipoId}/proyectos/{proyectoId}/conversaciones` | `201` con la conversación persistida. El servidor asigna título inicial y creador. |
| Abrir | `GET /equipos/{equipoId}/proyectos/{proyectoId}/conversaciones/{conversacionId}` | `200` con conversación y mensajes. |

Usá `401` para sesión ausente o inválida, `403` para falta de membresía o equipo distinto del activo y `404` para un proyecto o conversación fuera del ámbito autorizado.

### Cambios de persistencia

Propuesta de migración `backend/alembic/versions/0006_conversaciones.py` con revisión anterior `0005`.

| Tabla | Datos y restricciones |
| --- | --- |
| `conversaciones` | UUID como clave primaria. Claves foráneas a `proyectos` y `usuarios` para proyecto y creador. Título y fechas con zona horaria. Índice por proyecto y fecha de actualización. Listado por `fecha_actualizacion DESC` con `id` como desempate. |
| `mensajes` | UUID como clave primaria. Claves foráneas a conversación y autor, este último opcional para el agente. Rol restringido a `usuario` o `agente` y autoría coherente con el rol. Contenido y fecha con zona horaria. Índice por conversación y fecha. Historial por `fecha_creacion ASC` con `id` como desempate. |

La migración agrega las dos tablas sobre el esquema del CU-001. Para las pruebas, prepará una base aislada con un proyecto configurado, dos miembros autorizados, un usuario sin membresía y conversaciones de otro proyecto. Insertá mensajes de prueba con autores distintos y una respuesta del agente. El saldo, los consumos, las propuestas y el vínculo con assets se agregan en sus etapas.

### Orden de trabajo y pruebas

| Paso | Archivos previstos | Verificación |
| --- | --- | --- |
| 1. Persistencia | `backend/alembic/versions/0006_conversaciones.py`, `backend/app/domain/conversacion.py`, `backend/app/infrastructure/persistence/conversaciones.py` | Aplicar `alembic upgrade head` en una base de pruebas que parta de `0005`. Verificar que se pueden abrir los proyectos anteriores, las restricciones de autoría y el orden de recuperación. |
| 2. Autorización y HTTP | `backend/app/domain/interactuar_agente.py`, `backend/app/presentation/conversaciones.py`, `backend/app/main.py`, `backend/tests/test_conversaciones_http.py` | Probar lista vacía, alta `201`, detalle vacío y detalle con mensajes. Comprobar que el segundo integrante accede y ve la autoría original. Probar `401`, `403` y `404`, incluida una conversación de otro proyecto del mismo equipo. |
| 3. Recorrido de interfaz | `frontend/src/agente/CtrPresentacionAgente.tsx`, `frontend/src/agente/pantallas.tsx`, `frontend/src/agente/api.ts`, montaje en `frontend/src/proyectos/pantallas.tsx` | Ver en navegador carga, lista vacía, creación, selección, cambio de proyecto y reapertura tras recargar. Verificar un error recuperable. Ejecutar `pnpm build` y las regresiones de acceso y proyectos del backend sobre la base de pruebas. |

### Revisión de cierre de la Etapa 1

Se verificaron la migración `0006`, la compilación del frontend y las 62 pruebas del backend en una base aislada. En Chrome se verificaron la creación, el reintento tras un fallo de carga, el cambio de proyecto y la reapertura del historial con otro integrante, incluidos autores y orden. El recorrido manual y la trazabilidad del código figuran en el [README](../../README.md#cu-002-etapa-1-conversaciones-e-historial). La implementación de la Etapa 2 requiere la revisión de este resultado.

## Trazabilidad de diseño

- La [planilla del caso principal, pp. 1–4](<CU-002 - Planilla final.docx (2).pdf>) y las planillas de los casos `002` a `006` fijan el comportamiento.
- El [diagrama de clases v3](v3_DiagramaClasesCU1CU2.png) fija la distribución de responsabilidades. La actualización de [D-SEC-002](D-SEC-002.png) debe reflejar `CU-002-005`, `CtrPresentacionAgente`, `RecuperarContexto` y el cierre transaccional.
- [AGENTS.md](../../AGENTS.md) registra las decisiones aprobadas para implementar. La trazabilidad del código y las pruebas se documentará en el `README.md` al cerrar cada etapa.
- `ResumenConversacion`, `DetalleConversacion` y `ContextoInteraccion` son estructuras internas de transferencia. El historial como entrada para PydanticAI se incorpora en la Etapa 3. El [README](../../README.md#cu-002-etapa-2-recuperar-contexto) describe la prueba manual y el diagnóstico por solicitud.
- La [prueba manual de la Etapa 3](../../README.md#cu-002-etapa-3-chat-progresivo-y-créditos) documenta el proveedor real y las consultas de saldo y consumo. El reintento de solicitudes incompletas se acota al último turno de la conversación.
- La [prueba manual de la Etapa 4](../../README.md#cu-002-etapa-4-propuestas-de-generación) cubre una consulta común, una propuesta sin modelo y una por cada modelo aprobado. Para la revisión del diagrama v3, la asociación de la propuesta con la conversación se materializa mediante la respuesta persistida. La herramienta la prepara en el turno y la tarjeta aparece tras el commit.
