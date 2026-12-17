# Revisión del CU-001 de Drawy

**El recorrido principal del CU-001 está implementado y las 52 pruebas automatizadas pasaron.** La revisión confirmó la generación de una vista previa, la confirmación transaccional, la conservación de los documentos y la reapertura de proyectos del equipo. La diferencia funcional más concreta está en el orden de autorización de la API: con una sesión válida, una solicitud con JSON mal formado puede recibir un error de formato antes de que se compruebe la membresía. Reproduje el caso con JSON y verifiqué que en ese escenario la comprobación de membresía no se ejecuta.

La revisión fue de solo lectura sobre el código y la base del MVP. Ejecuté las pruebas de escritura en una base y un directorio de archivos descartables. También pasaron la comprobación de TypeScript y la compilación de producción de Vite. La suite no consumió la API de OpenAI.

## 1. Correspondencia con el diagrama de clases

Usé el diagrama de clases como referencia estructural, las cinco planillas para el comportamiento y `AGENTS.md` para las decisiones posteriores. La revisión corresponde al árbol de trabajo actual, incluidas las mejoras visuales y las consultas de proyectos existentes. [Diagrama de clases](<./DiagramaClasesCU1CU2.png>) · [AGENTS.md](<../AGENTS.md#L64>)

| Clases del diseño implementadas | Diferencia concreta que debería reflejar el diagrama |
|---|---|
| `PantallaProyectos`, `FormularioNuevoProyecto`, `AnalisisContexto`, `VistaPreviaContexto`, `Canvas` | Son componentes funcionales React. Las operaciones `mostrar…` se materializan mediante renderizado condicional y las acciones mediante callbacks. `PantallaProyectos` recibe proyectos, estados de consulta y callbacks para crear y abrir. El formulario recibe `File[]` y permite quitar adjuntos. La vista previa recibe `ResultadoContexto` y muestra el error de guardado. El éxito se muestra en `Canvas`, que recibe el proyecto con su contexto y representa la vista mínima acordada. [Componentes de presentación](<../frontend/src/proyectos/pantallas.tsx#L15>) |
| `CtrPresentacionProyecto` | Conserva `datos`, `adjuntos` y el estado de navegación con hooks. `gestionarGeneracionContexto()` toma los datos desde ese estado. `gestionarConfirmacionCreacion()` toma el `vistaPreviaId` y lo envía a la API. Se suma `gestionarApertura(proyectoId)` y una consulta de listado. Dibujar la relación con las Boundary mediante props y callbacks, y la relación con las controladoras de negocio mediante HTTP. [Controladora React](<../frontend/src/proyectos/CtrPresentacionProyecto.tsx#L29>) · [Cliente HTTP](<../frontend/src/proyectos/api.ts#L54>) |
| `CtrCrearProyecto`, `CtrValidarPertenencia` | `solicitar_generacion_contexto(usuario_id, equipo_id, datos, adjuntos=())` devuelve `VistaPreviaTemporal \| ResultadoValidacion`. `confirmar_creacion(usuario_id, equipo_id, vista_previa_id)` devuelve `tuple[Proyecto, ContextoProyecto]`. `_validar_informacion_inicial(datos, adjuntos)` permanece privado. `CtrCrearProyecto` accede a los repositorios mediante el gestor de transacciones. `validar_pertenencia(usuario_id, equipo_id) -> bool` mantiene la responsabilidad diseñada y delega en `RepositorioMembresia.exist_by`. [Creación y confirmación](<../backend/app/domain/crear_proyecto.py#L25>) · [Pertenencia](<../backend/app/domain/pertenencia.py#L6>) |
| `CtrGenerarContextoInicial`, `CtrGuardarAdjuntos` | La generación devuelve `tuple[ResultadoContexto, tuple[DocumentoProcesado, ...]] \| ResultadoValidacion` e inyecta `ServicioIA`, `ProcesadorDocumentos` y `LectorWeb`. El guardado recibe `Proyecto`, los documentos procesados, el repositorio ligado a la transacción y la lista de ubicaciones escritas. Devuelve `None` e incorpora `compensar(ubicaciones)`. La dependencia para escribir archivos es `AlmacenamientoArchivos`. [Generación](<../backend/app/domain/generar_contexto_inicial.py#L18>) · [Guardado de adjuntos](<../backend/app/domain/guardar_adjuntos.py#L14>) |
| `Proyecto`, `ContextoProyecto`, `DocumentoReferencia` | `Proyecto` explicita `equipo_id`, `usuario_id` y `datos_iniciales`. `nombre` deriva de los datos iniciales y `descripcion` existe como proyección para el listado. `ContextoProyecto` incorpora `proyecto_id` y cambia `contenido: String` por `contenido: ResultadoContexto`. `DocumentoReferencia` incorpora `proyecto_id` y `ubicacion`, y `contenido` sigue siendo el texto extraído. Ambos exponen `contenido` directamente, sin `obtenerContenido()`. Mantener las cardinalidades de un contexto por proyecto y cero o más documentos, representadas en código mediante UUID y respaldadas por claves foráneas. [Entidades](<../backend/app/domain/proyecto.py#L9>) |
| `Usuario`, `Equipo`, `Membresia` | `Usuario` conserva los atributos previstos. `Equipo` tiene `id` y `nombre`. `Membresia` explicita ambos UUID y `obtener_rol() -> str`. Actualizar el tipo actual de `rol`, dibujado como `RolEquipo`, y conservar la relación muchos a muchos. Saldo y operaciones de crédito quedan pendientes del CU-002. [Entidades de acceso](<../backend/app/domain/acceso.py#L6>) |
| `RepositorioProyecto`, `RepositorioContextoProyecto`, `RepositorioDocumentoReferencia`, `RepositorioMembresia` | `RepositorioProyecto.save(proyecto, vista_previa_id) -> bool` informa si se insertó y agrega `buscar_confirmado`, `listar_por_equipo` y `buscar_por_equipo`. Los otros dos `save` devuelven `None`. `find_by_proyecto` devuelve el contexto tipado. `RepositorioDocumentoReferencia` todavía carece de `findBy` y `findActivosByProyecto`. `RepositorioMembresia.exist_by` mantiene la consulta booleana. [Repositorios de proyecto](<../backend/app/infrastructure/persistence/proyectos.py#L13>) · [Repositorio de membresía](<../backend/app/infrastructure/persistence/acceso.py#L37>) |
| `ProcesadorDocumentos`, `ExtractorDocumento`, `ExtractorMarkItDown`, `ExtractorOCR`, `ServicioIA`, `AdaptadorPydanticAI`, `Agent` | Strategy conserva los participantes. El procesador recibe dos estrategias y devuelve `DocumentoProcesado`. Adapter conserva `generar_contexto(prompt) -> ResultadoContexto` como operación asíncrona. `Agent` es externo y el adaptador usa `run`. `solicitarRespuesta` y `run_stream_events` quedan asociados al CU-002. Los detalles de ambos patrones están en la sección 3. |

**Clases y tipos adicionales que conviene incorporar al diseño del CU-001**

- **Acceso y consulta.** `AccesoDemo`, `AccesoLocal`, `RepositorioUsuarios`, `SesionesLocales`, `SesionLocal`, `CtrConsultarProyectos` y `ResumenProyecto`. La nueva controladora valida pertenencia y ofrece `listar(usuario_id, equipo_id) -> list[ResumenProyecto]` y `abrir(usuario_id, equipo_id, proyecto_id) -> tuple[Proyecto, ContextoProyecto] | None`. El listado calcula la descripción a partir de la organización o el resumen aprobado. [Acceso local](<../backend/app/domain/autenticacion.py#L9>) · [Consulta de proyectos](<../backend/app/domain/consultar_proyectos.py#L9>)
- **Generación y revisión.** `LectorWeb` y `PaginaWebLeida`, `VistasPreviasTemporales` y `VistaPreviaTemporal`, `ServicioIASimulado`, `FuenteWebContexto`, `FuenteDocumentalContexto` y `DocumentoProcesado`. El diagrama ya menciona `DatosInicialesProyecto`, `ArchivoAdjunto`, `ResultadoValidacion` y `ResultadoContexto` como tipos. Al dibujarlos, mostrar el resumen, las inferencias, los apartados anulables y el estado de cada fuente. `_ContextoAnalizado` es el esquema interno del adaptador. [DTO de contexto](<../backend/app/domain/contexto.py#L11>) · [DTO de adjuntos](<../backend/app/domain/documentos.py#L17>) · [Lector web](<../backend/app/infrastructure/lector_web.py#L113>)
- **Persistencia y transporte.** Agregar `GestorTransaccionesProyecto`, `TransaccionProyecto` y `AlmacenamientoArchivos`. En la vista de presentación, los DTO HTTP `RespuestaVistaPrevia`, `SolicitudConfirmacion`, `RespuestaProyecto`, `RespuestaResumenProyecto` y `ErroresDatosIniciales`, además de los DTO de acceso, pueden documentarse como contratos. `DetalleContexto` es un componente auxiliar compartido por la vista previa y el Canvas. [Transacción](<../backend/app/infrastructure/persistence/proyectos.py#L110>) · [Contratos HTTP](<../backend/app/presentation/proyectos.py#L28>) · [Detalle de contexto](<../frontend/src/proyectos/pantallas.tsx#L306>)

El diagrama conjunto también muestra `RecuperarContexto`, los controladores y Boundary de conversación, y las entidades y repositorios de mensajes, assets, créditos y generación. Son piezas pendientes del CU-002. Lo mismo aplica al atributo y operación `siempreEnContexto` de `DocumentoReferencia`. Para la secuencia del CU-001, actualizar la validación como llamada privada de `CtrCrearProyecto`, incorporar la traducción HTTP, mostrar la recopilación de fuentes y sustituir el reenvío de datos por la confirmación con UUID. La apertura del Canvas debe quedar después del commit. [Secuencia D-SEC-01](<./D-SEC-01.png>)

## 2. Arquitectura de tres estratos

| Estrato | Verificación |
|---|---|
| **3 — Presentación** | React conserva el borrador y los archivos seleccionados, coordina navegación y muestra errores. FastAPI traduce el transporte, aplica límites a la solicitud, extrae la identidad de la sesión y convierte resultados de negocio a HTTP. La comprobación de extensión y tamaño en React da respuesta inmediata al usuario. El backend vuelve a validar. [React](<../frontend/src/proyectos/CtrPresentacionProyecto.tsx#L29>) · [FastAPI](<../backend/app/presentation/proyectos.py#L65>) |
| **2 — Lógica de negocio** | Contiene las entidades y decide cuándo se puede analizar, confirmar o abrir un proyecto. `CtrCrearProyecto` orquesta el alta, `CtrGenerarContextoInicial` consolida fuentes y `CtrGuardarAdjuntos` coordina el almacenamiento y el registro. Las controladoras de negocio operan con tipos propios de Drawy y desconocen los tipos de PydanticAI. [Búsqueda y autorización](<../backend/app/domain/consultar_proyectos.py#L9>) · [Coordinación de fuentes](<../backend/app/domain/generar_contexto_inicial.py#L18>) |
| **1 — Infraestructura** | Alberga repositorios concretos, transacciones, sesiones, vistas previas, almacenamiento local, Strategy, lectura web y Adapter. El `lifespan` de FastAPI arma el grafo e inyecta las dependencias, incluidos el proveedor de IA y los extractores. Los tres repositorios de alta se crean sobre la misma conexión. [Composición](<../backend/app/main.py#L37>) · [Conexión compartida](<../backend/app/infrastructure/persistence/proyectos.py#L110>) |

La separación de responsabilidades coincide con lo acordado. Hay una diferencia en **las dependencias de código** respecto de la redacción estricta de la justificación arquitectónica: la ejecución baja de presentación a negocio y de negocio a infraestructura, pero infraestructura importa entidades y DTO de negocio para persistirlos o transformarlos. A la vez, negocio referencia contratos y componentes ubicados en infraestructura, tal como dispone `AGENTS.md`. Conviene distinguir el sentido de las llamadas del sentido de los imports en D-ARQ-001. Para las vistas de datos y despliegue, documentar SQLAlchemy Core con SQL explícito, PostgreSQL en Docker, originales en disco local, sesiones y vistas previas en memoria, y autenticación local. Clerk y S3 corresponden al diseño objetivo. [Justificación arquitectónica](<./Justificación arquitectonica - Drawy.pdf>) · [Decisiones acordadas](<../AGENTS.md#L64>)

## 3. Patrones GoF

### Strategy

| Rol GoF | Participante y operación |
|---|---|
| **Context** | `ProcesadorDocumentos` recibe `_markitdown` y `_ocr`, ambos de tipo `ExtractorDocumento`. `procesar_documento(ArchivoAdjunto) -> DocumentoProcesado` valida, selecciona y delega. `_seleccionar_estrategia_pdf(ArchivoAdjunto) -> ExtractorDocumento` encapsula la decisión para PDF. [Procesador, líneas 109–150](<../backend/app/infrastructure/documentos.py#L109>) |
| **Strategy** | `ExtractorDocumento` es un `Protocol` con `extraer_texto(ArchivoAdjunto) -> str`. Las estrategias satisfacen el contrato estructuralmente. [Contrato, línea 34](<../backend/app/infrastructure/documentos.py#L34>) |
| **ConcreteStrategy** | `ExtractorMarkItDown.extraer_texto` normaliza la codificación de TXT y convierte TXT o PDF textual. `ExtractorOCR.extraer_texto` utiliza `_comando` para Tesseract local con `spa+eng`, conserva el texto embebido y rasteriza las páginas que requieren OCR. [MarkItDown, línea 38](<../backend/app/infrastructure/documentos.py#L38>) · [OCR, línea 62](<../backend/app/infrastructure/documentos.py#L62>) |
| **Client** | `CtrGenerarContextoInicial` llama a `procesar_documento` para cada adjunto y usa `DocumentoProcesado`. El punto de composición proporciona las estrategias concretas. [Invocación, línea 69](<../backend/app/domain/generar_contexto_inicial.py#L69>) · [Inyección, línea 50](<../backend/app/main.py#L50>) |

La variación está en el algoritmo de extracción. El procesador elige MarkItDown para TXT y PDF textual. Si corresponde OCR, esa estrategia reutiliza el texto disponible por página y reconoce las páginas sin texto útil según su heurística. Para el TFI, dibujar **dos referencias a la interfaz y una elección por llamada**. Esto permite sustituir un extractor manteniendo el contrato que usan el coordinador y la confirmación.

### Adapter

| Rol GoF | Participante y operación |
|---|---|
| **Target** | `ServicioIA` declara `async generar_contexto(prompt: str) -> ResultadoContexto`. `ServicioIASimulado` satisface el mismo contrato para pruebas y demo. [Contrato y simulador, línea 12](<../backend/app/infrastructure/ia.py#L12>) |
| **Adapter** | `AdaptadorPydanticAI` implementa el contrato mediante composición. Su atributo `_agente: Agent[None, _ContextoAnalizado]` se construye con un `Model`, instrucciones y `NativeOutput` estricto. `generar_contexto` ejecuta el agente, normaliza apartados e inferencias y traduce fallos del proveedor, del esquema y de tiempo a `ErrorGeneracionContexto`. [Esquema, línea 36](<../backend/app/infrastructure/adaptador_pydantic_ai.py#L36>) · [Adaptador, línea 56](<../backend/app/infrastructure/adaptador_pydantic_ai.py#L56>) |
| **Adaptee** | El `Agent` externo de PydanticAI. La operación usada es `await self._agente.run(prompt)` y el adaptador convierte `respuesta.output` a `ResultadoContexto`. Configuración y credenciales de OpenAI se resuelven en infraestructura. [Invocación, línea 65](<../backend/app/infrastructure/adaptador_pydantic_ai.py#L65>) · [Configuración, línea 13](<../backend/app/infrastructure/ia_config.py#L13>) |
| **Client** | `CtrGenerarContextoInicial` construye el JSON con formulario, texto de documentos y páginas web, llama a `ServicioIA` y añade el resultado de la recopilación de fuentes. [Cliente, línea 24](<../backend/app/domain/generar_contexto_inicial.py#L24>) |

El adaptador aísla la API de `Agent`, su esquema de salida, su respuesta y sus excepciones. El modo simulado o real se selecciona al componer la aplicación. En la implementación actual, `LectorWeb` recupera el contenido web antes de la llamada al agente. El agente recibe las fuentes como datos y tiene instrucciones de producir hechos respaldados, inferencias separadas y `null` cuando falta información. La validación comprueba la forma de la respuesta. La fidelidad de cada afirmación a las fuentes queda sujeta a la revisión del usuario. [Instrucciones del agente](<../backend/app/infrastructure/adaptador_pydantic_ai.py#L14>)

## 4. Cumplimiento funcional

| Caso | Camino básico, alternativas y diferencias |
|---|---|
| **CU-001-001 — Crear y configurar** | El usuario inicia sesión y opera en el equipo activo preseleccionado de la demo. Desde Proyectos puede crear, analizar, revisar, volver a editar conservando los adjuntos, confirmar y abrir el Canvas mínimo. El listado permite volver a abrir proyectos del equipo. Los caminos sin documentos, sin membresía, con datos incompletos y con fallo de análisis están implementados. Ante un fallo de guardado, la UI queda en la vista previa y permite reintentar. La generación por sí sola conserva un borrador temporal. [Planilla principal](<./CU - 001 - Plantilla final.pdf>) · [Flujo de presentación](<../frontend/src/proyectos/CtrPresentacionProyecto.tsx#L81>) |
| **CU-001-002 — Validar pertenencia** | Se identifica al usuario por sesión y se comprueba la dupla usuario-equipo en PostgreSQL. Generación, confirmación, listado y apertura requieren membresía. **Diferencia verificada:** con una sesión de prueba sin membresía, un JSON mal formado devolvió `422` con cero comprobaciones de membresía. Un JSON válido devolvió `403` y realizó la comprobación. En ambos casos se detuvo el flujo antes de extracción e IA. La discrepancia está entre la lectura del cuerpo HTTP y la comprobación de negocio. [Planilla de pertenencia](<./CU-001-002-Validar pertenencia al equipo..pdf>) · [Orden de la ruta](<../backend/app/presentation/proyectos.py#L144>) |
| **CU-001-003 — Validar información inicial** | Se pide nombre no vacío y al menos una fuente adicional. Tras procesar documentos y URLs, se devuelve un error si ninguna fuente aporta información. Nombre vacío y falta de fuentes devuelven al formulario con el borrador conservado. La implementación considera suficiente la presencia de texto en organización, redes o competidores. Una página leída que solo aporta metadatos también puede superar el umbral. Si la regla «fuente válida» exige suficiente contenido empresarial, ese umbral sigue siendo más permisivo que la planilla. [Planilla de validación](<./CU-001-003-Validar información inicial del proyecto..pdf>) · [Suficiencia de fuentes](<../backend/app/domain/generar_contexto_inicial.py#L24>) |
| **CU-001-004 — Generar contexto inicial** | Se consolida formulario, documentos y sitios. La vista previa presenta resumen, apartados, inferencias, información insuficiente y estado de cada fuente. Si una fuente falla, se continúa cuando quedan otras utilizables. Si falla la generación, se conserva el borrador para reintentar. La UI muestra un indicador general desde el envío y enumera etapas informativas. El backend realiza las validaciones antes del análisis efectivo. [Planilla de generación](<./CU-001-004-Generar contexto inicial del proyecto.pdf>) · [Análisis y vista previa](<../frontend/src/proyectos/pantallas.tsx#L205>) |
| **CU-001-005 — Adjuntar documentos** | El selector incorpora PDF y TXT al borrador y permite quitarlos o reemplazarlos. Se admiten hasta cinco, con PDF de hasta 30 MiB y 100 páginas, y TXT de hasta 10 MiB. La UI comprueba extensión y tamaño al seleccionar. El backend comprueba el formato real y legibilidad al generar, por lo que un archivo corrupto puede aparecer temporalmente entre los seleccionados y recién entonces informarse como fallido. Un documento útil puede ser la única fuente adicional al nombre. Solo los documentos procesados y admitidos en el presupuesto de análisis quedan disponibles para confirmación. La planilla debería precisar estas etapas y qué significa «documentos proporcionados» en la postcondición del caso principal. [Planilla de adjuntos](<./CU-001-005-Adjuntar documentos de referencia.pdf>) · [Validación y extracción](<../backend/app/infrastructure/documentos.py#L114>) |

La ampliación web admite hasta tres URLs, con portada y hasta tres páginas adicionales por sitio. Recupera título, descripción y texto, limita cada página a 1 MiB, 12.000 caracteres y 6 segundos, y registra errores por fuente. El lector valida URLs, destinos resueltos por DNS y redirecciones. Este recorrido usa HTTP y extracción de HTML, sin navegador automatizado. [Límites y reglas](<../backend/app/infrastructure/lector_web.py#L17>) · [Lectura y descarga](<../backend/app/infrastructure/lector_web.py#L117>)

## 5. Persistencia y almacenamiento

- **Esquema real.** Consulté `drawy_tfi_mvp` en PostgreSQL **16.13**, con Alembic en **`0005`**. `usuarios`, `equipos` y `membresias` respaldan el acceso. `proyectos` conserva equipo, autor, nombre, `datos_iniciales` en JSONB y `vista_previa_id` único. `contextos_proyecto` conserva un `contenido` JSONB por proyecto. `documentos_referencia` guarda nombre, `contenido` en `TEXT`, `ubicacion` relativa y fecha. La tabla de documentos ya carece de la columna binaria. [Esquema de proyectos](<../backend/alembic/versions/0003_proyectos.py>) · [Migración de originales](<../backend/alembic/versions/0004_documentos_locales.py#L14>)
- **Comprobación de datos existentes.** Encontré **4 proyectos, 4 contextos y 3 documentos**. Los tres documentos tenían texto, una ruta canónica `<proyecto UUID>/<documento UUID>.<extensión>` y un archivo presente y no vacío. Esa comprobación acredita la correspondencia actual. La comparación de integridad byte a byte está cubierta en la prueba de almacenamiento y en las migraciones mediante SHA-256. `0004` verifica la copia antes de retirar `original`; `0005` verifica el archivo con extensión, cambia la referencia y retira la ruta anterior después del commit. [Almacenamiento local](<../backend/app/infrastructure/almacenamiento_archivos.py#L19>) · [Migración de extensiones](<../backend/alembic/versions/0005_extension_originales.py#L20>)
- **Vista previa e idempotencia.** Una vista dura 30 minutos y queda ligada al usuario y equipo. Una nueva generación reemplaza la anterior. Conserva datos, contexto, bytes originales y texto de los adjuntos admitidos. La confirmación usa esa vista tal como fue generada. La restricción única y `ON CONFLICT DO NOTHING` aseguran que un reintento concurrente recupere el mismo proyecto para el mismo usuario y equipo. El diagnóstico crudo de IA se devuelve en la vista previa y se excluye del JSON persistido. [Vistas temporales](<../backend/app/infrastructure/vistas_previas.py#L10>) · [Inserción idempotente](<../backend/app/infrastructure/persistence/proyectos.py#L17>) · [Exclusión del diagnóstico](<../backend/app/domain/contexto.py#L64>)
- **Transacción y compensación.** Proyecto, contexto y referencias se insertan en una transacción de PostgreSQL. Los originales se escriben en archivos temporales y se trasladan a la ruta final. Si falla el alta, se revierte la transacción y se intenta retirar cada archivo escrito. Si se desconoce el resultado del commit, se comprueba si el proyecto existe antes de borrar. Si esa comprobación también falla, el código conserva los archivos y registra el incidente. La prueba con fallo inducido confirmó rollback de las tres tablas, retiro del archivo y reintento sin otro análisis. [Confirmación](<../backend/app/domain/crear_proyecto.py#L57>) · [Compensación](<../backend/app/domain/guardar_adjuntos.py#L40>) · [Prueba de rollback](<../backend/tests/test_confirmacion_db.py#L27>)

El directorio se configura con `DRAWY_DOCUMENTOS_DIR`. Las rutas se construyen con UUID y extensión validada, y el almacenamiento comprueba que el destino sea canónico. Las rutas HTTP de listado y apertura devuelven metadatos y contexto. El código actual carece de una ruta pública de descarga de originales. [Validación de rutas de archivo](<../backend/app/infrastructure/almacenamiento_archivos.py#L23>) · [Consultas HTTP](<../backend/app/presentation/proyectos.py#L196>)

## 6. Inventario de pruebas

**Resultado de ejecución compartido por todas las pruebas listadas: 52 aprobadas, 0 fallos y 0 omitidas, en 20,6 segundos.** Las suites HTTP usaron FastAPI y PostgreSQL reales en una base aislada, con `ServicioIASimulado`. MarkItDown, Tesseract y las escrituras en disco se ejercitaron localmente. Las pruebas del adaptador ejecutaron PydanticAI con modelos de prueba o transporte HTTP simulado. Las pruebas de `LectorWeb` controlaron las respuestas HTTP y DNS. La llamada real a OpenAI confirmada previamente en la conversación queda como evidencia histórica y no se volvió a ejecutar en esta revisión.

### Acceso y sesión — CU-001-002

[test_acceso_http.py](<../backend/tests/test_acceso_http.py#L53>) · [test_sesiones.py](<../backend/tests/test_sesiones.py#L9>)

| Prueba | Comportamiento |
|---|---|
| `test_integrante_autenticado_puede_operar_en_el_equipo_activo` | Autoriza a un miembro en su equipo. |
| `test_usuario_autenticado_sin_membresia_recibe_403` | Rechaza a un visitante autenticado. |
| `test_la_sesion_solo_permite_comprobar_el_equipo_activo` | Restringe la sesión al equipo activo. |
| `test_credenciales_incorrectas_no_crean_una_sesion` | Rechaza credenciales inválidas. |
| `test_formulario_incompleto_no_devuelve_la_password` | Excluye la contraseña de la respuesta de error. |
| `test_pertenencia_requiere_token_valido` | Exige un token válido. |
| `test_cerrar_sesion_invalida_el_token` | Invalida el token tras el cierre. |
| `test_el_origen_del_frontend_puede_enviar_el_token` | Comprueba que CORS admite `Authorization`. |
| `test_la_sesion_conserva_usuario_y_equipo_hasta_vencer` | Comprueba identidad y vencimiento con reloj controlado. |

### Flujo HTTP de proyectos — CU-001-001 a CU-001-005

[test_proyectos_http.py](<../backend/tests/test_proyectos_http.py#L42>)

| Prueba | Comportamiento |
|---|---|
| `test_requiere_sesion_y_pertenencia_antes_de_validar_el_formulario` | Comprueba autorización previa a la validación de negocio con JSON bien formado. |
| `test_pide_nombre_y_fuente_empresarial` | Exige nombre y fuente adicional. |
| `test_genera_vista_previa_estructurada_y_marca_apartados_faltantes` | Comprueba salida estructurada y campos faltantes. |
| `test_url_invalida_o_no_publica_no_aporta_informacion` | Rechaza la URL como fuente utilizable. |
| `test_combina_texto_y_adjunto_valido_y_reporta_documento_roto` | Continúa con fuentes válidas e informa el fallo del adjunto. |
| `test_confirma_la_vista_previa_y_conserva_el_proyecto_en_reintentos_concurrentes` | Devuelve el mismo proyecto en confirmaciones concurrentes. |
| `test_restringe_la_consulta_de_proyectos_al_equipo_activo` | Aísla listado y detalle por equipo. |
| `test_confirmar_requiere_membresia_y_vista_previa_vigente` | Comprueba autorización y disponibilidad de la vista. |
| `test_txt_puede_ser_la_unica_fuente_y_llega_a_la_vista_previa` | Admite nombre más un TXT como única fuente. |
| `test_rechaza_documento_corrupto_y_permite_reemplazarlo` | Verifica rechazo y segundo envío con archivo válido. |
| `test_aplica_limites_de_cantidad_y_tamano` | Aplica límites de carga. |
| `test_permite_pdf_de_30_mib_y_rechaza_un_byte_adicional` | Verifica el límite exacto del PDF. |
| `test_visitante_no_puede_procesar_adjuntos` | Impide la extracción a un visitante. |

### Coordinación, validación y vista previa — CU-001-002, CU-001-003 y CU-001-004

[test_contexto.py](<../backend/tests/test_contexto.py#L19>)

| Prueba | Comportamiento |
|---|---|
| `test_no_invoca_ia_si_falla_la_pertenencia_o_la_validacion` | Comprueba que ambos rechazos preceden a IA. |
| `test_fallo_controlado_permite_reintentar_con_los_mismos_datos` | Verifica el reintento tras un fallo de generación. |
| `test_consolida_fuentes_y_conserva_el_resultado_aunque_algunas_fallen` | Une fuentes utilizables y conserva el diagnóstico de las fallidas. |
| `test_rechaza_fuentes_insuficientes_y_omite_documento_que_supera_presupuesto` | Rechaza falta de fuentes útiles y aplica el presupuesto de texto. |
| `test_la_vista_pertenece_al_usuario_y_equipo_y_se_reemplaza_al_regenerar` | Comprueba aislamiento y reemplazo de la vista. |
| `test_expiracion_de_la_vista` | Comprueba vencimiento mediante reloj controlado. |

### Strategy y almacenamiento — CU-001-005 y confirmación del CU-001-001

[test_documentos.py](<../backend/tests/test_documentos.py#L29>) · [test_almacenamiento_archivos.py](<../backend/tests/test_almacenamiento_archivos.py#L10>) · [test_confirmacion_db.py](<../backend/tests/test_confirmacion_db.py#L27>)

| Prueba | Comportamiento |
|---|---|
| `test_txt_utf8_y_pdf_textual_se_leen_con_markitdown` | Ejecuta la extracción real de ambos formatos. |
| `test_pdf_escaneado_se_reconoce_con_tesseract_local` | Ejecuta OCR real sobre un PDF escaneado. |
| `test_rechaza_archivo_corrupto_binario_vacio_y_pdf_largo` | Rechaza entradas ilegibles o fuera de límite. |
| `test_respeta_el_plazo_del_ocr_y_reporta_el_archivo` | Inyecta un timeout y comprueba el error por archivo. |
| `test_conserva_el_original_y_la_extraccion_completa_y_los_envia_al_simulador` | Comprueba el original en la vista temporal y el texto íntegro en la solicitud al simulador. |
| `test_guarda_por_identificadores_y_verifica_los_bytes` | Comprueba la ruta por UUID y la integridad del archivo. |
| `test_rechaza_ubicaciones_que_no_sean_relativas_y_canonicas` | Rechaza ubicaciones inválidas. |
| `test_hace_rollback_de_las_tres_entidades_y_reintenta_sin_analizar` | Inyecta el fallo con PostgreSQL y disco reales, comprueba rollback, compensación, reintento e idempotencia. |

### Adapter y lectura web — CU-001-004

[test_adaptador_pydantic_ai.py](<../backend/tests/test_adaptador_pydantic_ai.py#L32>) · [test_lector_web.py](<../backend/tests/test_lector_web.py#L9>)

| Prueba | Comportamiento |
|---|---|
| `test_genera_resultado_drawy_con_solo_datos_del_formulario` | Traduce la salida de formulario a `ResultadoContexto`. |
| `test_envia_documentos_y_web_como_datos_y_traduce_resumen_e_inferencias` | Comprueba el mensaje de entrada y la traducción del resultado. |
| `test_traduce_respuesta_fuera_de_esquema_a_error_drawy` | Convierte una salida inválida en error propio. |
| `test_error_del_proveedor_no_expone_detalles_y_permite_reintentar` | Comprueba el error sanitizado y la recuperación. |
| `test_modo_predeterminado_es_simulado` | Verifica la selección predeterminada. |
| `test_modo_real_requiere_configuracion_explicita` | Exige modelo y credenciales para el modo real. |
| `test_proveedor_no_admitido_no_activa_simulador` | Rechaza la configuración inválida de proveedor. |
| `test_configuracion_openai_inyecta_el_adaptador_sin_llamar_a_la_red` | Comprueba la inyección del adaptador configurado. |
| `test_transporte_openai_solicita_json_estricto_y_traduce_rate_limit` | Verifica el contrato de salida y la traducción de HTTP 429 con transporte simulado. |
| `test_extrae_metadatos_y_prioriza_tres_paginas_del_sitio` | Recupera metadatos y prioriza hasta tres páginas. |
| `test_no_descarga_destinos_locales_o_con_credenciales` | Bloquea destinos fuera de la política. |
| `test_valida_destino_de_redireccion_antes_de_descargar` | Aplica la validación a la redirección. |
| `test_resolvedor_entrega_la_ip_publica_y_rechaza_respuestas_mixtas` | Comprueba la selección de IP y el rechazo de resoluciones mixtas. |
| `test_conserva_la_portada_si_una_pagina_adicional_falla` | Verifica la recuperación parcial del sitio. |
| `test_no_sigue_redireccion_externa_desde_pagina_adicional` | Mantiene la exploración adicional dentro del sitio permitido. |
| `test_limita_la_descarga_por_bloques_sin_content_length` | Aplica el límite aun sin longitud declarada. |

**Cobertura pendiente.** Falta una prueba automatizada de navegador para el indicador, la conservación de adjuntos al volver a editar y el reintento visible de análisis o confirmación. También quedan sin cobertura específica el orden de autorización con un cuerpo mal formado, el PDF con texto e imagen escaneada en una misma página, la migración automatizada con filas históricas pobladas y la respuesta perdida durante el commit. El build de Vite y la revisión de los componentes cubren compilación e inspección del flujo de interfaz. [Configuración del frontend](<../frontend/package.json>) · [Suite de confirmación](<../backend/tests/test_confirmacion_db.py#L27>)

## 7. Clasificación final

**Diferencias aceptadas que requieren actualizar la documentación.** Incorporar el acceso local, el equipo preseleccionado, las Boundary React y las rutas HTTP, `CtrConsultarProyectos`, la síntesis web, los DTO estructurados y la confirmación mediante `vistaPreviaId`. En el modelo de persistencia, mostrar la transacción compartida y `AlmacenamientoArchivos`, con texto y referencia en PostgreSQL y original en disco. Actualizar D-SEC-01 y las vistas arquitectónicas con el flujo real y el despliegue local. [Decisiones en AGENTS.md](<../AGENTS.md#L64>) · [Trazabilidad en el README](<../README.md#L169>)

**Posibles problemas de implementación que requieren revisión.**

1. **Orden de autorización.** La ruta de generación lee y valida el cuerpo antes de comprobar la membresía. La comprobación en memoria confirmó la diferencia entre `422` y `403`. Es el hallazgo con impacto más directo sobre el camino de rechazo especificado. [Ruta de generación](<../backend/app/presentation/proyectos.py#L144>)
2. **Criterio de suficiencia y aceptación de documentos.** Un campo no vacío o una página con metadatos puede bastar para iniciar análisis. En sentido inverso, un archivo legible que exceda el presupuesto acumulado de 100.000 caracteres queda fuera de la confirmación. Conviene definir en la planilla qué cuenta como fuente válida y si la postcondición exige conservar también un original válido que quedó fuera del análisis. [Coordinación de fuentes y límites](<../backend/app/domain/generar_contexto_inicial.py#L24>)
3. **OCR en páginas mixtas.** La detección opera por página. Si una página combina un encabezado seleccionable con un cuerpo escaneado, puede conservarse el encabezado y omitirse el cuerpo de imagen. Es un límite de la heurística observado en código y pendiente de prueba específica. [Selección de estrategia](<../backend/app/infrastructure/documentos.py#L138>)

**Mejoras opcionales fuera de lo necesario para el MVP.** Liberar vistas expiradas en segundo plano, dado que su vencimiento actualmente impide confirmar pero la memoria se limpia al acceder o generar otra vista. Incorporar una comprobación de conciliación entre disco y PostgreSQL para caídas abruptas o fallos de compensación. Añadir automatización de navegador para los caminos visuales ya implementados. [Expiración en memoria](<../backend/app/infrastructure/vistas_previas.py#L20>) · [Resultado incierto del commit](<../backend/app/infrastructure/persistence/proyectos.py#L122>)
