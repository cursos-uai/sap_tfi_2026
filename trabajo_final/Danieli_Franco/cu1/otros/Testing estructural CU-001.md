# Testing estructural de la validación del CU-001

La validación de la solicitud comprueba la pertenencia del usuario al equipo y, si se confirma, valida los datos iniciales del proyecto. Los rangos de líneas son inclusivos y corresponden al árbol de trabajo con base en `b054851`.

## Métodos y tipos

### `CtrCrearProyecto.validar_solicitud_generacion()`

- **Ubicación.** [`backend/app/domain/crear_proyecto.py`, líneas 40–46](../../backend/app/domain/crear_proyecto.py#L40).
- **Parámetros.** Recibe `usuario_id: UUID`, `equipo_id: UUID`, `datos: DatosInicialesProyecto` y `adjuntos: tuple[ArchivoAdjunto, ...] = ()`.
- **Retorno.** Al hacer `await` devuelve `ResultadoValidacion`. Si la consulta de pertenencia devuelve `False`, levanta `SinPertenenciaAlEquipo` antes de validar los datos. [`backend/app/domain/crear_proyecto.py`, líneas 17–18](../../backend/app/domain/crear_proyecto.py#L17)

```python
    async def validar_solicitud_generacion(
        self, usuario_id: UUID, equipo_id: UUID, datos: DatosInicialesProyecto,
        adjuntos: tuple[ArchivoAdjunto, ...] = (),
    ) -> ResultadoValidacion:
        if not await self._validar_pertenencia.validar_pertenencia(usuario_id, equipo_id):
            raise SinPertenenciaAlEquipo
        return self._validar_informacion_inicial(datos, adjuntos)
```

### `CtrCrearProyecto._validar_informacion_inicial()`

- **Ubicación.** [`backend/app/domain/crear_proyecto.py`, líneas 102–130](../../backend/app/domain/crear_proyecto.py#L102).
- **Parámetros.** Recibe `datos: DatosInicialesProyecto` y `adjuntos: tuple[ArchivoAdjunto, ...]`. La tupla es obligatoria en esta firma y puede estar vacía.
- **Retorno.** Devuelve `ResultadoValidacion` con los errores acumulados. Un diccionario vacío representa una validación satisfactoria.

```python
    def _validar_informacion_inicial(
        self, datos: DatosInicialesProyecto, adjuntos: tuple[ArchivoAdjunto, ...]
    ) -> ResultadoValidacion:
        errores: dict[str, str] = {}
        if not datos.nombre.strip():
            errores["nombre"] = "Ingresá el nombre del proyecto."
        elif len(datos.nombre) > 120:
            errores["nombre"] = "El nombre puede tener hasta 120 caracteres."

        fuentes = (datos.organizacion, datos.sitio_web, datos.redes_sociales, datos.competidores)
        if len(adjuntos) > MAX_ADJUNTOS:
            errores["adjuntos"] = f"Podés adjuntar hasta {MAX_ADJUNTOS} archivos."
        if not adjuntos and not any(fuente.strip() for fuente in fuentes):
            errores["informacion_empresarial"] = "Ingresá al menos una fuente de información empresarial."

        urls = datos.urls_sitios()
        if len(urls) > MAX_URLS_SITIOS:
            errores["sitio_web"] = f"Ingresá hasta {MAX_URLS_SITIOS} URLs, una por línea."
        elif any(len(url) > MAX_CARACTERES_URL for url in urls):
            errores["sitio_web"] = f"Cada URL puede tener hasta {MAX_CARACTERES_URL} caracteres."

        for campo, limite in (
            ("organizacion", 4000),
            ("redes_sociales", 2000),
            ("competidores", 2000),
        ):
            if len(getattr(datos, campo)) > limite:
                errores[campo] = f"Ingresá hasta {limite} caracteres."
        return ResultadoValidacion(errores)
```

### `CtrValidarPertenencia.validar_pertenencia()`

- **Ubicación.** [`backend/app/domain/pertenencia.py`, líneas 10–11](../../backend/app/domain/pertenencia.py#L10).
- **Parámetros.** Recibe `usuario_id: UUID` y `equipo_id: UUID`.
- **Retorno.** Al hacer `await` devuelve `bool`. Delega la consulta a `RepositorioMembresia.exist_by()`, que usa `SELECT EXISTS` con ambos identificadores. [`backend/app/infrastructure/persistence/acceso.py`, líneas 41–55](../../backend/app/infrastructure/persistence/acceso.py#L41)

```python
    async def validar_pertenencia(self, usuario_id: UUID, equipo_id: UUID) -> bool:
        return await self._repositorio.exist_by(usuario_id, equipo_id)
```

### Tipos compartidos

| Tipo | Estructura y origen |
| --- | --- |
| `UUID` | Tipo `uuid.UUID` de la biblioteca estándar de Python. Identifica al usuario y al equipo. |
| `DatosInicialesProyecto` | Modelo Pydantic con `nombre`, `organizacion`, `sitio_web`, `redes_sociales` y `competidores`, todos `str` con valor por defecto `""`. `urls_sitios()` devuelve una `tuple[str, ...]` de líneas recortadas, sin líneas vacías y sin duplicados. [`backend/app/domain/contexto.py`, líneas 11–21](../../backend/app/domain/contexto.py#L11) |
| `ArchivoAdjunto` | Dataclass con `nombre: str` y `contenido: bytes`. El límite de cantidad es `MAX_ADJUNTOS = 5`. [`backend/app/domain/documentos.py`, línea 4](../../backend/app/domain/documentos.py#L4) · [`backend/app/domain/documentos.py`, líneas 16–23](../../backend/app/domain/documentos.py#L16) |
| `ResultadoValidacion` | Dataclass con el atributo `errores: dict[str, str]`. [`backend/app/domain/contexto.py`, líneas 69–71](../../backend/app/domain/contexto.py#L69) |

## Pruebas de dominio

La llamada directa a `validar_solicitud_generacion()` llega al método privado cuando hay pertenencia. Las otras cuatro pruebas entran por `solicitar_generacion_contexto()`, que reutiliza la misma validación. [`backend/app/domain/crear_proyecto.py`, líneas 40–56](../../backend/app/domain/crear_proyecto.py#L40)

### `test_validar_solicitud_comprueba_pertenencia_y_datos_sin_generar`

Ejercita el rechazo por pertenencia, el error por falta de fuente y la aceptación de un adjunto como única fuente. El mock de `CtrValidarPertenencia` devuelve `False`, `True` y `True` en ese orden. [`backend/tests/test_contexto.py`, líneas 19–37](../../backend/tests/test_contexto.py#L19)

```python
    async def test_validar_solicitud_comprueba_pertenencia_y_datos_sin_generar(self):
        pertenencia = AsyncMock(spec=CtrValidarPertenencia)
        pertenencia.validar_pertenencia.side_effect = [False, True, True]
        generacion = AsyncMock(spec=CtrGenerarContextoInicial)
        controladora = CtrCrearProyecto(
            pertenencia, generacion, VistasPreviasTemporales(), AsyncMock(), AsyncMock(),
        )
        usuario, equipo = uuid4(), uuid4()
        datos = DatosInicialesProyecto(nombre="EcoLuz")

        with self.assertRaises(SinPertenenciaAlEquipo):
            await controladora.validar_solicitud_generacion(usuario, equipo, datos)
        invalida = await controladora.validar_solicitud_generacion(usuario, equipo, datos)
        self.assertIn("informacion_empresarial", invalida.errores)
        valida = await controladora.validar_solicitud_generacion(
            usuario, equipo, datos, (ArchivoAdjunto("ficha.txt", b"Instala luminarias."),),
        )
        self.assertEqual(valida.errores, {})
        generacion.generar_contexto.assert_not_awaited()
```

### `test_no_invoca_ia_si_falla_la_pertenencia_o_la_validacion`

Ejecuta las tres implementaciones con `RepositorioMembresia` simulado. Con `False` se levanta `SinPertenenciaAlEquipo`. Con `True`, la solicitud sin fuentes entra al método privado. Ambas salidas preceden a la IA y a la lectura web. [`backend/tests/test_contexto.py`, líneas 39–63](../../backend/tests/test_contexto.py#L39)

```python
    async def test_no_invoca_ia_si_falla_la_pertenencia_o_la_validacion(self):
        repositorio = AsyncMock(spec=RepositorioMembresia)
        repositorio.exist_by.side_effect = [False, True]
        proveedor = AsyncMock()
        lector = AsyncMock(spec=LectorWeb)
        controladora = CtrCrearProyecto(
            CtrValidarPertenencia(repositorio),
            CtrGenerarContextoInicial(
                proveedor, ProcesadorDocumentos(ExtractorMarkItDown(), ExtractorOCR()), lector
            ),
            VistasPreviasTemporales(),
            AsyncMock(),
            AsyncMock(),
        )
        usuario, equipo = uuid4(), uuid4()
        with self.assertRaises(SinPertenenciaAlEquipo):
            await controladora.solicitar_generacion_contexto(
                usuario, equipo, DatosInicialesProyecto(nombre="EcoLuz", sitio_web="https://ecoluz.example/")
            )
        validacion = await controladora.solicitar_generacion_contexto(
            usuario, equipo, DatosInicialesProyecto(nombre="Solo nombre")
        )
        self.assertIn("informacion_empresarial", validacion.errores)
        proveedor.generar_contexto.assert_not_awaited()
        lector.leer_sitio.assert_not_awaited()
```

### `test_fallo_controlado_permite_reintentar_con_los_mismos_datos`

Ejecuta las tres implementaciones con pertenencia positiva y repositorio simulado. Los datos válidos pasan la validación en el primer intento y en el reintento tras el fallo controlado de IA. [`backend/tests/test_contexto.py`, líneas 65–91](../../backend/tests/test_contexto.py#L65)

```python
    async def test_fallo_controlado_permite_reintentar_con_los_mismos_datos(self):
        repositorio = AsyncMock(spec=RepositorioMembresia)
        repositorio.exist_by.return_value = True
        vistas = VistasPreviasTemporales()
        controladora = CtrCrearProyecto(
            CtrValidarPertenencia(repositorio),
            CtrGenerarContextoInicial(
                ServicioIASimulado(fallar_primer_analisis=True, demora_segundos=0),
                ProcesadorDocumentos(ExtractorMarkItDown(), ExtractorOCR()),
                LectorWeb(),
            ),
            vistas,
            AsyncMock(),
            AsyncMock(),
        )
        usuario, equipo = uuid4(), uuid4()
        datos = DatosInicialesProyecto(nombre="EcoLuz", organizacion="Cooperativa")
        with patch.object(vistas, "guardar", wraps=vistas.guardar) as guardar:
            with self.assertRaises(ErrorGeneracionContexto):
                await controladora.solicitar_generacion_contexto(usuario, equipo, datos)
            guardar.assert_not_called()
            vista = await controladora.solicitar_generacion_contexto(usuario, equipo, datos)
            guardar.assert_called_once()

        original = vistas.obtener(vista.vista_previa_id, usuario, equipo)
        self.assertEqual(original.datos, datos)
        self.assertEqual(original.contexto.organizacion, "Cooperativa")
```

### `test_consolida_fuentes_y_conserva_el_resultado_aunque_algunas_fallen`

Pasa por los dos métodos de `CtrCrearProyecto` con texto, dos URLs y dos adjuntos. La pertenencia se resuelve mediante un mock de la controladora. Las aserciones corresponden a la consolidación posterior. [`backend/tests/test_contexto.py`, líneas 93–130](../../backend/tests/test_contexto.py#L93)

```python
    async def test_consolida_fuentes_y_conserva_el_resultado_aunque_algunas_fallen(self):
        pertenencia = AsyncMock(spec=CtrValidarPertenencia)
        pertenencia.validar_pertenencia.return_value = True
        servicio = AsyncMock()
        servicio.generar_contexto.return_value = ResultadoContexto(
            resumen_general="Resumen consolidado.", inferencias=("Inferencia respaldada.",), respuesta_cruda="{}",
        )
        lector = AsyncMock(spec=LectorWeb)
        lector.leer_sitio.side_effect = [
            (PaginaWebLeida('https://ecoluz.example/', titulo='EcoLuz', descripcion='Cooperativa',
                            texto='Fabricamos luminarias.', recortada=True),),
            (PaginaWebLeida('https://fallo.example/', error='No se pudo conectar.'),),
        ]
        vistas = VistasPreviasTemporales()
        controladora = CtrCrearProyecto(pertenencia, CtrGenerarContextoInicial(
            servicio, ProcesadorDocumentos(ExtractorMarkItDown(), ExtractorOCR()), lector,
        ), vistas, AsyncMock(), AsyncMock())
        usuario, equipo = uuid4(), uuid4()
        datos = DatosInicialesProyecto(nombre='Proyecto', organizacion='Sede en La Plata.',
                                      sitio_web='https://ecoluz.example/\nhttps://fallo.example/')
        vista = await controladora.solicitar_generacion_contexto(usuario, equipo, datos, (
            ArchivoAdjunto('ficha.txt', b'Ofrece mantenimiento.'), ArchivoAdjunto('roto.pdf', b'PDF invalido'),
        ))

        prompt = json.loads(servicio.generar_contexto.await_args.args[0])
        self.assertEqual(prompt['datos']['organizacion'], 'Sede en La Plata.')
        self.assertEqual(prompt['datos']['sitio_web'], 'https://ecoluz.example/')
        self.assertEqual(prompt['documentos'], [{'nombre': 'ficha.txt', 'texto': 'Ofrece mantenimiento.'}])
        self.assertEqual(prompt['fuentes_web'], [{'url': 'https://ecoluz.example/', 'titulo': 'EcoLuz',
                                                 'descripcion': 'Cooperativa', 'texto': 'Fabricamos luminarias.'}])
        guardada = vistas.obtener(vista.vista_previa_id, usuario, equipo)
        self.assertEqual(guardada.contexto.resumen_general, 'Resumen consolidado.')
        self.assertEqual(guardada.contexto.inferencias, ('Inferencia respaldada.',))
        self.assertEqual(guardada.contexto.respuesta_cruda, '{}')
        self.assertEqual(guardada.documentos[0].archivo.nombre, 'ficha.txt')
        self.assertTrue(guardada.contexto.fuentes_web[0].recortada)
        self.assertTrue(guardada.contexto.fuentes_web[1].error)
        self.assertTrue(guardada.contexto.fuentes_documentales[1].error)
```

### `test_conserva_el_original_y_la_extraccion_completa_y_los_envia_al_simulador`

Pasa por los dos métodos de `CtrCrearProyecto` con un TXT como única fuente. La prueba reemplaza la controladora de pertenencia por un mock y comprueba los datos extraídos al generar el contexto. [`backend/tests/test_documentos.py`, líneas 69–91](../../backend/tests/test_documentos.py#L69)

```python
    async def test_conserva_el_original_y_la_extraccion_completa_y_los_envia_al_simulador(self):
        pertenencia = AsyncMock(spec=CtrValidarPertenencia)
        pertenencia.validar_pertenencia.return_value = True
        servicio = AsyncMock()
        servicio.generar_contexto.return_value = ResultadoContexto()
        vistas = VistasPreviasTemporales()
        procesador = procesador_documentos()
        controladora = CtrCrearProyecto(
            pertenencia, CtrGenerarContextoInicial(servicio, procesador, LectorWeb()), vistas, AsyncMock(), AsyncMock(),
        )
        usuario, equipo = uuid4(), uuid4()
        archivo = ArchivoAdjunto("fuente.txt", ("Información empresarial. " * 100).encode())
        with patch.object(procesador, "procesar_documento", wraps=procesador.procesar_documento) as extraer:
            vista = await controladora.solicitar_generacion_contexto(
                usuario, equipo, DatosInicialesProyecto(nombre="EcoLuz"), (archivo,)
            )
            guardada = vistas.obtener(vista.vista_previa_id, usuario, equipo)
            extraer.assert_called_once()
        prompt = json.loads(servicio.generar_contexto.await_args.args[0])
        self.assertEqual(guardada.documentos[0].archivo, archivo)
        texto_completo = archivo.contenido.decode().strip()
        self.assertEqual(guardada.documentos[0].texto, texto_completo)
        self.assertEqual(prompt["documentos"], [{"nombre": "fuente.txt", "texto": texto_completo}])
```

## Pruebas HTTP de pertenencia

`GET /equipos/{equipo_id}/pertenencia` valida primero la sesión y el equipo activo. Con esos requisitos cumplidos, invoca `CtrValidarPertenencia.validar_pertenencia()`. Los casos de sesión ausente, inválida o cerrada y de equipo distinto al activo salen antes de esa invocación. La prueba `OPTIONS` corresponde a CORS. [`backend/app/presentation/acceso.py`, líneas 51–62](../../backend/app/presentation/acceso.py#L51) · [`backend/app/presentation/acceso.py`, líneas 91–99](../../backend/app/presentation/acceso.py#L91) · [`backend/tests/test_acceso_http.py`, líneas 63–67](../../backend/tests/test_acceso_http.py#L63) · [`backend/tests/test_acceso_http.py`, líneas 81–109](../../backend/tests/test_acceso_http.py#L81)

### `test_integrante_autenticado_puede_operar_en_el_equipo_activo`

Ejercita la pertenencia positiva a través de la API. [`backend/tests/test_acceso_http.py`, líneas 53–56](../../backend/tests/test_acceso_http.py#L53)

```python
    def test_integrante_autenticado_puede_operar_en_el_equipo_activo(self):
        token = self.login(MEMBER_EMAIL)
        status, data, _ = request("GET", f"/equipos/{ACTIVE_TEAM}/pertenencia", token=token)
        self.assertEqual((status, data), (200, {"pertenece": True}))
```

### `test_usuario_autenticado_sin_membresia_recibe_403`

Ejercita la pertenencia negativa a través de la API. El visitante tiene una sesión para el equipo activo y carece de membresía en él. [`backend/tests/test_acceso_http.py`, líneas 58–61](../../backend/tests/test_acceso_http.py#L58)

```python
    def test_usuario_autenticado_sin_membresia_recibe_403(self):
        token = self.login(OTHER_EMAIL)
        status, _, _ = request("GET", f"/equipos/{ACTIVE_TEAM}/pertenencia", token=token)
        self.assertEqual(status, 403)
```

## Pruebas HTTP de proyectos

`RUTA_VALIDACION` apunta a `POST /equipos/{equipo_id}/proyectos/validar-solicitud-generacion` y `RUTA` apunta a `POST /equipos/{equipo_id}/proyectos/contexto-previo`. Las dos rutas verifican la pertenencia antes de leer el cuerpo. Si la lectura entrega datos válidos para el contrato HTTP, ambas llegan a `CtrCrearProyecto.validar_solicitud_generacion()`, que vuelve a comprobar la pertenencia. La confirmación, el listado y el detalle también invocan la controladora de pertenencia por sus propios recorridos. [`backend/tests/test_proyectos_http.py`, líneas 7–41](../../backend/tests/test_proyectos_http.py#L7) · [`backend/app/presentation/proyectos.py`, líneas 141–199](../../backend/app/presentation/proyectos.py#L141) · [`backend/app/presentation/proyectos.py`, líneas 216–259](../../backend/app/presentation/proyectos.py#L216) · [`backend/app/domain/consultar_proyectos.py`, líneas 14–34](../../backend/app/domain/consultar_proyectos.py#L14)

### `test_requiere_sesion_y_pertenencia_antes_de_validar_el_formulario`

La variante sin sesión termina en la capa HTTP. La del visitante alcanza `CtrValidarPertenencia` y obtiene `False`. Ambos rechazos ocurren antes de llamar a `CtrCrearProyecto`. [`backend/tests/test_proyectos_http.py`, líneas 43–50](../../backend/tests/test_proyectos_http.py#L43)

```python
    def test_requiere_sesion_y_pertenencia_antes_de_validar_el_formulario(self):
        visitante = self.login(OTHER_EMAIL)
        for ruta in (RUTA_VALIDACION, RUTA):
            with self.subTest(ruta=ruta):
                status, _, _ = request("POST", ruta, body={})
                self.assertEqual(status, 401)
                status, _, _ = request("POST", ruta, body={}, token=visitante)
                self.assertEqual(status, 403)
```

### `test_comprueba_pertenencia_antes_de_validar_json_mal_formado`

Con el visitante, el `403` proviene de la pertenencia negativa. Con el integrante, la pertenencia es positiva y el `422` proviene del JSON mal formado. Los dos casos terminan antes de la validación de dominio de la solicitud. [`backend/tests/test_proyectos_http.py`, líneas 52–61](../../backend/tests/test_proyectos_http.py#L52)

```python
    def test_comprueba_pertenencia_antes_de_validar_json_mal_formado(self):
        for email, esperado in ((OTHER_EMAIL, 403), (MEMBER_EMAIL, 422)):
            token = self.login(email)
            for ruta in (RUTA_VALIDACION, RUTA):
                with self.subTest(email=email, ruta=ruta):
                    status, _, _ = request(
                        "POST", ruta, raw_body=b"{", token=token,
                        headers={"Content-Type": "application/json"},
                    )
                    self.assertEqual(status, esperado)
```

### `test_pide_nombre_y_fuente_empresarial`

Ejercita los tres métodos en ambas rutas. Observa los errores por nombre en blanco y ausencia de fuente. [`backend/tests/test_proyectos_http.py`, líneas 63–71](../../backend/tests/test_proyectos_http.py#L63)

```python
    def test_pide_nombre_y_fuente_empresarial(self):
        token = self.login(MEMBER_EMAIL)
        for ruta in (RUTA_VALIDACION, RUTA):
            with self.subTest(ruta=ruta):
                status, body, _ = request(
                    "POST", ruta, body={"nombre": "   ", "organizacion": " "}, token=token
                )
                self.assertEqual(status, 422)
                self.assertEqual(set(body["errores"]), {"nombre", "informacionEmpresarial"})
```

### `test_valida_con_adjunto_y_revalida_los_datos_recibidos_al_generar`

Ejercita los tres métodos en ambas rutas. El adjunto basta para pasar la validación inicial. Si no se adjunta en la solicitud siguiente, reaparece el error de fuente requerida. [`backend/tests/test_proyectos_http.py`, líneas 73–86](../../backend/tests/test_proyectos_http.py#L73)

```python
    def test_valida_con_adjunto_y_revalida_los_datos_recibidos_al_generar(self):
        token = self.login(MEMBER_EMAIL)
        datos = {"nombre": "EcoLuz"}
        archivos = [("ficha.txt", b"Instala luminarias.")]
        status, body, _ = enviar_adjuntos(token, datos, archivos, ruta=RUTA_VALIDACION)
        self.assertEqual((status, body), (204, None))

        status, body, _ = request("POST", RUTA, body=datos, token=token)
        self.assertEqual(status, 422)
        self.assertIn("informacionEmpresarial", body["errores"])

        status, body, _ = enviar_adjuntos(token, datos, archivos)
        self.assertEqual(status, 200)
        self.assertIn("vistaPreviaId", body)
```

### `test_genera_vista_previa_estructurada_y_marca_apartados_faltantes`

Ejercita los tres métodos al generar dos vistas previas con información de la organización. En la segunda también se evalúan los límites de cantidad y longitud de una URL dentro de los valores admitidos. [`backend/tests/test_proyectos_http.py`, líneas 88–105](../../backend/tests/test_proyectos_http.py#L88)

```python
    def test_genera_vista_previa_estructurada_y_marca_apartados_faltantes(self):
        token = self.login(MEMBER_EMAIL)
        datos = {"nombre": "EcoLuz", "organizacion": "Cooperativa de iluminación"}
        status, primera, headers = request("POST", RUTA, body=datos, token=token)
        self.assertEqual(status, 200)
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertEqual(primera["contexto"]["organizacion"], datos["organizacion"])
        self.assertEqual(primera["contexto"]["resumenGeneral"], datos["organizacion"])
        self.assertIsNone(primera["contexto"]["mision"])
        self.assertEqual(UUID(primera["vistaPreviaId"]).version, 4)

        status, nueva, _ = request(
            "POST", RUTA, body={**datos, "sitioWeb": "http://127.0.0.1/"}, token=token
        )
        self.assertEqual(status, 200)
        self.assertNotEqual(nueva["vistaPreviaId"], primera["vistaPreviaId"])
        self.assertIsNone(nueva["contexto"]["sitioWeb"])
        self.assertTrue(nueva["contexto"]["fuentesWeb"][0]["error"])
```

### `test_url_invalida_o_no_publica_no_aporta_informacion`

Ejercita los tres métodos. Las cadenas del campo web satisfacen la presencia de fuente y los límites de entrada. El error se origina después, al intentar obtener texto útil de la fuente. [`backend/tests/test_proyectos_http.py`, líneas 107–119](../../backend/tests/test_proyectos_http.py#L107)

```python
    def test_url_invalida_o_no_publica_no_aporta_informacion(self):
        token = self.login(MEMBER_EMAIL)
        status, body, _ = request(
            "POST", RUTA, body={"nombre": "EcoLuz", "sitioWeb": "sin-url"}, token=token
        )
        self.assertEqual(status, 422)
        self.assertIn("sitioWeb", body["errores"])
        status, body, _ = request(
            "POST", RUTA, body={"nombre": "EcoLuz", "sitioWeb": "http://127.0.0.1/"},
            token=token,
        )
        self.assertEqual(status, 422)
        self.assertIn("sitioWeb", body["errores"])
```

### `test_combina_texto_y_adjunto_valido_y_reporta_documento_roto`

Ejercita los tres métodos con organización y dos adjuntos. La detección del PDF roto ocurre durante el procesamiento posterior de documentos. [`backend/tests/test_proyectos_http.py`, líneas 121–131](../../backend/tests/test_proyectos_http.py#L121)

```python
    def test_combina_texto_y_adjunto_valido_y_reporta_documento_roto(self):
        token = self.login(MEMBER_EMAIL)
        status, body, _ = enviar_adjuntos(token, {"nombre": "EcoLuz", "organizacion": "Cooperativa"}, [
            ("ficha.txt", b"Instala luminarias."), ("roto.pdf", b"%PDF-1.7\n"),
        ])
        self.assertEqual(status, 200)
        contexto = body["contexto"]
        self.assertIn("Cooperativa", contexto["resumenGeneral"])
        self.assertIn("Instala luminarias", contexto["resumenGeneral"])
        self.assertIsNone(contexto["fuentesDocumentales"][0]["error"])
        self.assertTrue(contexto["fuentesDocumentales"][1]["error"])
```

### `test_confirma_la_vista_previa_y_conserva_el_proyecto_en_reintentos_concurrentes`

Ejercita los tres métodos al generar la vista previa. Las confirmaciones y las consultas vuelven a ejecutar la pertenencia. [`backend/tests/test_proyectos_http.py`, líneas 133–157](../../backend/tests/test_proyectos_http.py#L133)

```python
    def test_confirma_la_vista_previa_y_conserva_el_proyecto_en_reintentos_concurrentes(self):
        token = self.login(MEMBER_EMAIL)
        datos = {"nombre": "EcoLuz QA", "organizacion": "Cooperativa", "sitioWeb": "http://127.0.0.1/"}
        status, previa, _ = enviar_adjuntos(token, datos, [("referencia.txt", b"Instala luminarias.")])
        self.assertEqual(status, 200)
        ruta = f"/equipos/{ACTIVE_TEAM}/proyectos"
        solicitud = {"vistaPreviaId": previa["vistaPreviaId"]}

        def confirmar():
            return request("POST", ruta, body=solicitud, token=token)

        with ThreadPoolExecutor(max_workers=2) as executor:
            respuestas = list(executor.map(lambda _: confirmar(), range(2)))
        self.assertEqual([status for status, _, _ in respuestas], [200, 200])
        primero = respuestas[0][1]
        self.assertEqual(primero, respuestas[1][1])
        self.assertEqual(primero, confirmar()[1])
        self.assertEqual(primero["contexto"], previa["contexto"])
        self.assertEqual(primero["datosIniciales"]["nombre"], datos["nombre"])
        status, proyectos, _ = request("GET", ruta, token=token)
        self.assertEqual(status, 200)
        self.assertIn({"proyectoId": primero["proyectoId"], "nombre": datos["nombre"],
                       "descripcion": datos["organizacion"]}, proyectos)
        status, detalle, _ = request("GET", f"{ruta}/{primero['proyectoId']}", token=token)
        self.assertEqual((status, detalle), (200, primero))
```

### `test_restringe_la_consulta_de_proyectos_al_equipo_activo`

Ejercita `CtrValidarPertenencia` al listar o abrir proyectos con sesión. La consulta sin sesión se rechaza antes de llegar al método. [`backend/tests/test_proyectos_http.py`, líneas 159–167](../../backend/tests/test_proyectos_http.py#L159)

```python
    def test_restringe_la_consulta_de_proyectos_al_equipo_activo(self):
        integrante = self.login(MEMBER_EMAIL)
        visitante = self.login(OTHER_EMAIL)
        ruta = f"/equipos/{ACTIVE_TEAM}/proyectos"
        detalle = f"{ruta}/99999999-9999-4999-8999-999999999999"
        for consulta in (ruta, detalle):
            self.assertEqual(request("GET", consulta)[0], 401)
            self.assertEqual(request("GET", consulta, token=visitante)[0], 403)
        self.assertEqual(request("GET", detalle, token=integrante)[0], 404)
```

### `test_confirma_y_reabre_con_un_documento_fuera_del_presupuesto`

Ejercita los tres métodos al generar una vista previa con dos adjuntos como fuentes. La confirmación y la reapertura verifican pertenencia nuevamente. [`backend/tests/test_proyectos_http.py`, líneas 169–187](../../backend/tests/test_proyectos_http.py#L169)

```python
    def test_confirma_y_reabre_con_un_documento_fuera_del_presupuesto(self):
        token = self.login(MEMBER_EMAIL)
        status, previa, _ = enviar_adjuntos(token, {"nombre": "Documentos de EcoLuz"}, [
            ("analizado.txt", b"Fabricamos luminarias."),
            ("referencia.txt", b"Catalogo independiente\n" * 5000),
        ])
        self.assertEqual(status, 200, previa)
        analizado, referencia = previa["contexto"]["fuentesDocumentales"]
        self.assertIsNone(analizado["motivoOmision"])
        self.assertIsNone(referencia["error"])
        self.assertIn("100.000", referencia["motivoOmision"])
        self.assertNotIn("Catalogo independiente", previa["contexto"]["resumenGeneral"])

        ruta = f"/equipos/{ACTIVE_TEAM}/proyectos"
        status, confirmado, _ = request("POST", ruta, body={"vistaPreviaId": previa["vistaPreviaId"]}, token=token)
        self.assertEqual(status, 200, confirmado)
        self.assertEqual(confirmado["contexto"], previa["contexto"])
        status, reabierto, _ = request("GET", f"{ruta}/{confirmado['proyectoId']}", token=token)
        self.assertEqual((status, reabierto), (200, confirmado))
```

### `test_confirmar_requiere_membresia_y_vista_previa_vigente`

Ejercita los tres métodos en los pedidos de vista previa del integrante. Al confirmar, usa la pertenencia real para el visitante y el integrante. La variante sin sesión sale antes. [`backend/tests/test_proyectos_http.py`, líneas 189–199](../../backend/tests/test_proyectos_http.py#L189)

```python
    def test_confirmar_requiere_membresia_y_vista_previa_vigente(self):
        token = self.login(MEMBER_EMAIL)
        visitante = self.login(OTHER_EMAIL)
        ruta = f"/equipos/{ACTIVE_TEAM}/proyectos"
        status, primera, _ = request("POST", RUTA, body={"nombre": "Primera", "organizacion": "Cooperativa"}, token=token)
        self.assertEqual(status, 200)
        solicitud = {"vistaPreviaId": primera["vistaPreviaId"]}
        self.assertEqual(request("POST", ruta, body=solicitud)[0], 401)
        self.assertEqual(request("POST", ruta, body=solicitud, token=visitante)[0], 403)
        self.assertEqual(request("POST", RUTA, body={"nombre": "Nueva", "organizacion": "Cooperativa"}, token=token)[0], 200)
        self.assertEqual(request("POST", ruta, body=solicitud, token=token)[0], 409)
```

### `test_txt_puede_ser_la_unica_fuente_y_llega_a_la_vista_previa`

Ejercita los tres métodos con un TXT como única fuente. [`backend/tests/test_proyectos_http.py`, líneas 201–209](../../backend/tests/test_proyectos_http.py#L201)

```python
    def test_txt_puede_ser_la_unica_fuente_y_llega_a_la_vista_previa(self):
        token = self.login(MEMBER_EMAIL)
        status, body, _ = enviar_adjuntos(
            token, {"nombre": "EcoLuz"}, [("perfil.txt", "Cooperativa de iluminación".encode())]
        )
        self.assertEqual(status, 200)
        fuente = body["contexto"]["fuentesDocumentales"][0]
        self.assertEqual(fuente["nombre"], "perfil.txt")
        self.assertIn("Cooperativa de iluminación", fuente["extracto"])
```

### `test_rechaza_documento_corrupto_y_permite_reemplazarlo`

Ambos envíos ejercitan los tres métodos. El PDF corrupto supera la validación inicial de presencia y cantidad. La falla se produce al procesarlo. [`backend/tests/test_proyectos_http.py`, líneas 211–217](../../backend/tests/test_proyectos_http.py#L211)

```python
    def test_rechaza_documento_corrupto_y_permite_reemplazarlo(self):
        token = self.login(MEMBER_EMAIL)
        status, body, _ = enviar_adjuntos(token, {"nombre": "EcoLuz"}, [("roto.pdf", b"%PDF-1.7\n")])
        self.assertEqual(status, 422)
        self.assertIn("roto.pdf", body["errores"]["adjuntos"])
        status, _, _ = enviar_adjuntos(token, {"nombre": "EcoLuz"}, [("nuevo.txt", b"Cooperativa")])
        self.assertEqual(status, 200)
```

### `test_aplica_limites_de_cantidad_y_tamano`

En el envío con seis adjuntos, el parser multipart rechaza la carga después de comprobar la pertenencia y antes de invocar `CtrCrearProyecto`. El envío con un TXT demasiado grande pasa por ambos métodos de `CtrCrearProyecto` y el control de tamaño ocurre al procesar el archivo. [`backend/app/presentation/proyectos.py`, líneas 106–129](../../backend/app/presentation/proyectos.py#L106) · [`backend/app/infrastructure/documentos.py`, líneas 118–121](../../backend/app/infrastructure/documentos.py#L118) · [`backend/tests/test_proyectos_http.py`, líneas 219–228](../../backend/tests/test_proyectos_http.py#L219)

```python
    def test_aplica_limites_de_cantidad_y_tamano(self):
        token = self.login(MEMBER_EMAIL)
        datos = {"nombre": "EcoLuz"}
        for archivos in (
            [(f"archivo-{i}.txt", b"Cooperativa") for i in range(6)],
            [("grande.txt", b"A" * (10 * 1024 * 1024 + 1))],
        ):
            status, body, _ = enviar_adjuntos(token, datos, archivos)
            self.assertEqual(status, 422)
            self.assertIn("adjuntos", body["errores"])
```

### `test_permite_pdf_de_30_mib_y_rechaza_un_byte_adicional`

Los dos pedidos ejercitan los tres métodos. Los adjuntos cumplen el límite de cantidad del método privado. El procesamiento documental comprueba el tamaño de cada PDF. [`backend/tests/test_proyectos_http.py`, líneas 230–246](../../backend/tests/test_proyectos_http.py#L230)

```python
    def test_permite_pdf_de_30_mib_y_rechaza_un_byte_adicional(self):
        token = self.login(MEMBER_EMAIL)
        datos = {"nombre": "EcoLuz"}
        limite_pdf = 30 * 1024 * 1024
        pdf = pdf_textual(relleno=limite_pdf - len(pdf_textual()))
        self.assertEqual(len(pdf), limite_pdf)

        status, body, _ = enviar_adjuntos(token, datos, [("grande.PDF", pdf), ("otro.pdf", pdf)])
        self.assertEqual(status, 200, body)
        self.assertEqual(len(body["contexto"]["fuentesDocumentales"]), 2)
        for fuente in body["contexto"]["fuentesDocumentales"]:
            self.assertIn("Cooperativa textual EcoLuz", fuente["extracto"])
            self.assertIsNone(fuente["error"])

        status, body, _ = enviar_adjuntos(token, datos, [("excedido.pdf", pdf + b"\n")])
        self.assertEqual(status, 422)
        self.assertIn("30 MiB", body["errores"]["adjuntos"])
```

### `test_visitante_no_puede_procesar_adjuntos`

Ejercita `CtrValidarPertenencia` con resultado negativo. El rechazo ocurre antes de leer los adjuntos y llamar a `CtrCrearProyecto`. [`backend/tests/test_proyectos_http.py`, líneas 248–251](../../backend/tests/test_proyectos_http.py#L248)

```python
    def test_visitante_no_puede_procesar_adjuntos(self):
        token = self.login(OTHER_EMAIL)
        status, _, _ = enviar_adjuntos(token, {"nombre": "EcoLuz"}, [("roto.pdf", b"ilegible")])
        self.assertEqual(status, 403)
```

## Prueba de confirmación con PostgreSQL

### `test_hace_rollback_de_las_tres_entidades_y_reintenta_sin_analizar`

Ejecuta `CtrValidarPertenencia` con el repositorio real desde `confirmar_creacion()`. La prueba prepara la vista previa directamente y entra por la confirmación. Está habilitada cuando `DRAWY_TEST_PERSISTENCIA=1`. [`backend/tests/test_confirmacion_db.py`, líneas 27–85](../../backend/tests/test_confirmacion_db.py#L27)

```python
    async def test_hace_rollback_de_las_tres_entidades_y_reintenta_sin_analizar(self):
        engine = create_database_engine()
        self.addAsyncCleanup(engine.dispose)
        carpeta = self.enterContext(TemporaryDirectory())
        almacenamiento = AlmacenamientoArchivos(Path(carpeta))
        vistas = VistasPreviasTemporales()
        analisis = AsyncMock()
        usuario, equipo = INTEGRANTE.id, EQUIPO_ACTIVO.id
        archivo = ArchivoAdjunto("origen.TXT", b"\xef\xbb\xbfTexto original.")
        contexto = ResultadoContexto(
            resumen_general="Resumen confirmado", inferencias=("Inferencia",),
            fuentes_web=(FuenteWebContexto(url="https://empresa.example/", titulo="Empresa"),),
            respuesta_cruda="Diagnóstico temporal",
        )
        vista = vistas.guardar(usuario, equipo, DatosInicialesProyecto(nombre="Confirmación QA"), contexto,
                               (DocumentoProcesado(archivo, "Texto original."),))
        controladora = CtrCrearProyecto(CtrValidarPertenencia(RepositorioMembresia(engine)), analisis, vistas,
                                        GestorTransaccionesProyecto(engine), CtrGuardarAdjuntos(almacenamiento))
        guardado = RepositorioDocumentoReferencia.save
        ids = []

        async def guardar_y_fallar(repositorio, documento):
            ids.append(documento.proyecto_id)
            self.assertEqual(almacenamiento.leer(documento.ubicacion), archivo.contenido)
            await guardado(repositorio, documento)
            raise OperationalError(None, None, OSError("Fallo de prueba"))

        with patch.object(RepositorioDocumentoReferencia, "save", guardar_y_fallar):
            with self.assertRaises(ErrorGuardarProyecto):
                await controladora.confirmar_creacion(usuario, equipo, vista.vista_previa_id)
        self.assertEqual(vistas.obtener(vista.vista_previa_id, usuario, equipo), vista)
        self.assertEqual(list(Path(carpeta).iterdir()), [])
        async with engine.connect() as conexion:
            for tabla, campo in (("proyectos", "id"), ("contextos_proyecto", "proyecto_id"),
                                 ("documentos_referencia", "proyecto_id")):
                cantidad = await conexion.scalar(text(f"SELECT count(*) FROM {tabla} WHERE {campo} = :id"),
                                                 {"id": ids[0]})
                self.assertEqual(cantidad, 0)

        proyecto, confirmado = await controladora.confirmar_creacion(usuario, equipo, vista.vista_previa_id)
        self.assertEqual(confirmado.contenido.model_dump(), contexto.model_dump())
        self.assertIsNone(confirmado.contenido.respuesta_cruda)
        self.assertIsNone(vistas.obtener(vista.vista_previa_id, usuario, equipo))
        async with engine.connect() as conexion:
            filas = await conexion.execute(text("""
                SELECT id, nombre, contenido, ubicacion FROM documentos_referencia WHERE proyecto_id = :id
            """), {"id": proyecto.id})
            documento = filas.one()
            self.assertEqual((documento.nombre, documento.contenido), (archivo.nombre, "Texto original."))
            self.assertEqual(documento.ubicacion, f"{proyecto.id}/{documento.id}.txt")
            self.assertEqual(almacenamiento.leer(documento.ubicacion), archivo.contenido)

        self.assertEqual(await controladora.confirmar_creacion(usuario, equipo, vista.vista_previa_id),
                         (proyecto, confirmado))
        self.assertEqual(len(list((Path(carpeta) / str(proyecto.id)).iterdir())), 1)

        with self.assertRaises(VistaPreviaNoDisponible):
            await controladora.confirmar_creacion(usuario, equipo, uuid4())
        analisis.generar_contexto.assert_not_called()
```

## Preparación de las pruebas de chat

`ChatPostgreSQLTest.asyncSetUp()` genera y confirma un proyecto antes de cada uno de sus cinco casos. La generación ejecuta los tres métodos. La confirmación vuelve a invocar la pertenencia. Para el CU-001, el código relevante es la preparación compartida. La clase está habilitada cuando `DRAWY_TEST_PERSISTENCIA=1`. [`backend/tests/test_chat_db.py`, líneas 32–67](../../backend/tests/test_chat_db.py#L32) · [`backend/tests/test_chat_db.py`, líneas 103–173](../../backend/tests/test_chat_db.py#L103)

```python
    async def asyncSetUp(self):
        from app.main import app

        self.proveedor = ProveedorControlado()

        @asynccontextmanager
        async def servicio(_):
            yield self.proveedor

        self.enterContext(patch("app.main.servicio_ia_configurado", servicio))
        await self.enterAsyncContext(app.router.lifespan_context(app))
        self.engine = app.state.database
        self.cliente = await self.enterAsyncContext(httpx2.AsyncClient(
            transport=httpx2.ASGITransport(app=app), base_url="http://testserver",
        ))
        saldo_inicial = await self.saldo()
        self.addAsyncCleanup(self.fijar_saldo, saldo_inicial)
        self.headers = await self.login(MEMBER_EMAIL)
        self.proyectos = f"/equipos/{EQUIPO_ACTIVO.id}/proyectos"
        previa = await self.cliente.post(
            f"{self.proyectos}/contexto-previo", headers=self.headers,
            data={"datos": json.dumps({"nombre": "EcoLuz", "organizacion": "Cooperativa de luminarias."})},
            files=[
                ("adjuntos", ("activo.txt", b"Fabricamos luminarias de cobre.")),
                ("adjuntos", ("pasivo.txt", b"Catalogo historico de acero.")),
            ],
        )
        self.assertEqual(previa.status_code, 200, previa.text)
        proyecto = await self.cliente.post(
            self.proyectos, headers=self.headers, json={"vistaPreviaId": previa.json()["vistaPreviaId"]},
        )
        self.assertEqual(proyecto.status_code, 200, proyecto.text)
        self.proyecto_id = UUID(proyecto.json()["proyectoId"])
        self.ruta = f"{self.proyectos}/{self.proyecto_id}/conversaciones"
```

## Observaciones para el grafo de flujo de control

- En `validar_solicitud_generacion()`, el resultado de pertenencia determina la salida por excepción o la llamada al método privado. La prueba directa fuerza ambos resultados con un mock. La prueba `test_no_invoca_ia_si_falla_la_pertenencia_o_la_validacion` usa la implementación real de pertenencia con el repositorio simulado.
- En `_validar_informacion_inicial()`, la decisión de la línea 114 usa cortocircuito. Con adjuntos, omite `any()`. Con la tupla vacía, busca una fuente con texto después de aplicar `strip()`. Las ramas que agregan errores en las líneas 109, 113, 119, 121 y 129 quedan sin un caso identificado en estas pruebas. La prueba HTTP de seis archivos se detiene en el parser.
- En `validar_pertenencia()`, el cuerpo tiene una única sentencia de retorno y carece de decisiones propias. Los valores `True` y `False` provienen de la dependencia.

La asignación de recorridos se basa en la lectura del código. El intento de ejecutar las pruebas de dominio se detuvo al importar `pydantic`, que faltaba en el entorno virtual local. Las pruebas HTTP y PostgreSQL quedaron sin ejecutar en esta revisión.
