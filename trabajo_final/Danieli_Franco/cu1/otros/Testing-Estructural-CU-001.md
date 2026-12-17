# Testing estructural del CU-001

La ejecución se realizó el 7 de diciembre de 2026. La unidad bajo prueba fue `CtrCrearProyecto._validar_informacion_inicial()`, del estrato de lógica de negocio, asociada al CU-001-003 **Validar información inicial del proyecto**. Recibe un `DatosInicialesProyecto` y una tupla de `ArchivoAdjunto`. Devuelve un `ResultadoValidacion` con el diccionario completo de errores. [Código de la unidad](../../backend/app/domain/crear_proyecto.py#L102)

## Implementación

| Archivo | Cambio |
| --- | --- |
| [backend/app/domain/crear_proyecto.py](../../backend/app/domain/crear_proyecto.py#L102) | Cálculo explícito de la suficiencia de fuentes y actualización de los tres límites de texto. |
| [frontend/src/proyectos/pantallas.tsx](../../frontend/src/proyectos/pantallas.tsx#L66) | Ayuda por campo y validación al editar. Cuenta puntos de código Unicode igual que Python, conserva la entrada excedida y bloquea el envío hasta corregirla. |
| [backend/tests/test_validar_informacion_inicial.py](../../backend/tests/test_validar_informacion_inicial.py#L9) | Cuatro pruebas directas de la unidad, con aserciones sobre el diccionario completo. |
| `doc_desarrollo/cu1/Testing-Estructural-CU-001.md` | Informe de resultados para el TFI. |

Las pruebas existentes carecían de expectativas ligadas a los tres límites anteriores. La unidad conserva su firma y el bucle sobre los tres campos. FastAPI sigue aplicando la validación de negocio tanto en la validación de la solicitud como en la generación de contexto. [Rutas del CU-001](../../backend/app/presentation/proyectos.py#L157)

### Restricciones definitivas

| Campo o constante | Máximo inclusivo |
| --- | ---: |
| Nombre obligatorio | 120 caracteres |
| Organización | 1500 caracteres |
| Redes sociales | 500 caracteres |
| Competidores | 1000 caracteres |
| `MAX_ADJUNTOS` | 5 archivos |
| `MAX_URLS_SITIOS` | 3 URLs distintas |
| `MAX_CARACTERES_URL` | 2048 caracteres por URL |

Al obtener las URLs, el modelo recorta espacios al comienzo y al final de cada línea, omite las líneas vacías y elimina duplicados conservando el orden de inserción. Para calcular la suficiencia inicial, cuenta la existencia de adjuntos o de algún campo empresarial con texto después de recortar espacios. [Datos de contexto y constantes de URLs](../../backend/app/domain/contexto.py#L6) · [Constante de adjuntos](../../backend/app/domain/documentos.py#L4)

### Código definitivo de la unidad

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

        tiene_adjuntos = bool(adjuntos)

        tiene_informacion_empresarial = any(
            fuente.strip() for fuente in fuentes
        )

        informacion_suficiente = (
            tiene_adjuntos or tiene_informacion_empresarial
        )

        if not informacion_suficiente:
            errores["informacion_empresarial"] = "Ingresá al menos una fuente de información empresarial."

        urls = datos.urls_sitios()
        if len(urls) > MAX_URLS_SITIOS:
            errores["sitio_web"] = f"Ingresá hasta {MAX_URLS_SITIOS} URLs, una por línea."
        elif any(len(url) > MAX_CARACTERES_URL for url in urls):
            errores["sitio_web"] = f"Cada URL puede tener hasta {MAX_CARACTERES_URL} caracteres."

        for campo, limite in (
            ("organizacion", 1500),
            ("redes_sociales", 500),
            ("competidores", 1000),
        ):
            if len(getattr(datos, campo)) > limite:
                errores[campo] = f"Ingresá hasta {limite} caracteres."
        return ResultadoValidacion(errores)
```

## Casos de prueba

Cada prueba crea una controladora con dependencias simuladas e invoca directamente el método privado. Las entradas y el resultado pertenecen al dominio. La ejecución de estos cuatro casos es local y está aislada de HTTP, persistencia, servicios externos y proveedores de IA.

| Caso | Nombre | Organización | Sitio web | Redes sociales | Competidores | Adjuntos |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| CP-001 | Vacío | 0 caracteres | Vacío | 0 caracteres | 0 caracteres | 0 |
| CP-002 | 121 caracteres | 1501 caracteres | 4 URLs distintas, separadas por saltos de línea | 501 caracteres | 1001 caracteres | 6 |
| CP-003 | `EcoLuz` | 0 caracteres | 1 URL de 2049 caracteres | 0 caracteres | 0 caracteres | 0 |
| CP-004 | 120 caracteres | 1500 caracteres | 3 URLs distintas, una de 2048 caracteres | 500 caracteres | 1000 caracteres | 5 |

### Código de las pruebas

[Archivo de pruebas](../../backend/tests/test_validar_informacion_inicial.py)

```python
import unittest
from unittest.mock import Mock

from app.domain.contexto import MAX_CARACTERES_URL, MAX_URLS_SITIOS, DatosInicialesProyecto
from app.domain.crear_proyecto import CtrCrearProyecto
from app.domain.documentos import MAX_ADJUNTOS, ArchivoAdjunto


class ValidarInformacionInicialTest(unittest.TestCase):
    def setUp(self) -> None:
        self.controladora = CtrCrearProyecto(
            validar_pertenencia=Mock(),
            generar_contexto=Mock(),
            vistas_previas=Mock(),
            transacciones=Mock(),
            guardar_adjuntos=Mock(),
        )

    def test_cp_001_informacion_inicial_vacia(self) -> None:
        resultado = self.controladora._validar_informacion_inicial(DatosInicialesProyecto(), ())

        self.assertEqual(resultado.errores, {
            "nombre": "Ingresá el nombre del proyecto.",
            "informacion_empresarial": "Ingresá al menos una fuente de información empresarial.",
        })

    def test_cp_002_supera_limites(self) -> None:
        datos = DatosInicialesProyecto(
            nombre="N" * 121,
            organizacion="O" * 1501,
            sitio_web="\n".join(f"https://empresa-{i}.example/" for i in range(MAX_URLS_SITIOS + 1)),
            redes_sociales="R" * 501,
            competidores="C" * 1001,
        )
        adjuntos = tuple(ArchivoAdjunto(f"ficha-{i}.txt", b"Referencia") for i in range(6))

        resultado = self.controladora._validar_informacion_inicial(datos, adjuntos)

        self.assertEqual(resultado.errores, {
            "nombre": "El nombre puede tener hasta 120 caracteres.",
            "adjuntos": "Podés adjuntar hasta 5 archivos.",
            "sitio_web": f"Ingresá hasta {MAX_URLS_SITIOS} URLs, una por línea.",
            "organizacion": "Ingresá hasta 1500 caracteres.",
            "redes_sociales": "Ingresá hasta 500 caracteres.",
            "competidores": "Ingresá hasta 1000 caracteres.",
        })

    def test_cp_003_url_demasiado_extensa(self) -> None:
        base = "https://ecoluz.example/"
        url = base + "a" * (MAX_CARACTERES_URL + 1 - len(base))
        datos = DatosInicialesProyecto(nombre="EcoLuz", sitio_web=url)

        resultado = self.controladora._validar_informacion_inicial(datos, ())

        self.assertEqual(resultado.errores, {
            "sitio_web": f"Cada URL puede tener hasta {MAX_CARACTERES_URL} caracteres.",
        })

    def test_cp_004_acepta_limites_inclusivos(self) -> None:
        base = "https://ecoluz.example/"
        urls = [base + "a" * (MAX_CARACTERES_URL - len(base))]
        urls.extend(f"https://empresa-{i}.example/" for i in range(MAX_URLS_SITIOS - 1))
        datos = DatosInicialesProyecto(
            nombre="N" * 120,
            organizacion="O" * 1500,
            sitio_web="\n".join(urls),
            redes_sociales="R" * 500,
            competidores="C" * 1000,
        )
        adjuntos = tuple(ArchivoAdjunto(f"ficha-{i}.txt", b"Referencia") for i in range(MAX_ADJUNTOS))

        resultado = self.controladora._validar_informacion_inicial(datos, adjuntos)

        self.assertEqual(resultado.errores, {})
```

### Resultados por caso

Las cuatro aserciones de igualdad pasaron. Cada diccionario observado coincidió íntegramente con el esperado.

| Caso | Resultado esperado y observado en `ResultadoValidacion.errores` | Estado final |
| --- | --- | --- |
| CP-001 | `nombre` = «Ingresá el nombre del proyecto.»<br>`informacion_empresarial` = «Ingresá al menos una fuente de información empresarial.» | Aprobado |
| CP-002 | `nombre` = «El nombre puede tener hasta 120 caracteres.»<br>`adjuntos` = «Podés adjuntar hasta 5 archivos.»<br>`sitio_web` = «Ingresá hasta 3 URLs, una por línea.»<br>`organizacion` = «Ingresá hasta 1500 caracteres.»<br>`redes_sociales` = «Ingresá hasta 500 caracteres.»<br>`competidores` = «Ingresá hasta 1000 caracteres.» | Aprobado |
| CP-003 | `sitio_web` = «Cada URL puede tener hasta 2048 caracteres.» | Aprobado |
| CP-004 | `{}` | Aprobado |

En la ejecución previa al cambio, CP-001 y CP-003 pasaron. CP-002 falló porque el diccionario traía los errores de nombre, adjuntos y sitio web, y faltaban los errores de organización, redes sociales y competidores. La misma prueba pasó con los límites nuevos.

### Comandos y evidencia de ejecución

Se usó el entorno existente de Python 3.14.2 y `unittest`. Se instaló coverage.py 7.18.0 en una carpeta local de pruebas mediante `uv`. Los archivos de dependencias del proyecto se conservaron. En Windows se quitó `SSLKEYLOGFILE` del proceso de pruebas porque apuntaba a una ruta sin permiso de escritura para el entorno restringido.

Desde `backend/`, CP-001 a CP-003 se ejecutaron primero con instrumentación. Después de generar el informe de cobertura se ejecutó CP-004 en una corrida independiente.

```powershell
Remove-Item Env:SSLKEYLOGFILE -ErrorAction SilentlyContinue
$env:PYTHONUTF8 = '1'
uv pip install --native-tls --no-cache --python ../.local/cu01-venv/Scripts/python.exe --target ../.local/cu001-estructural-coverage coverage
$env:PYTHONPATH = (Resolve-Path '../.local/cu001-estructural-coverage').Path
$env:COVERAGE_FILE = '../.local/cu001-estructural.coverage'
../.local/cu01-venv/Scripts/python.exe -m coverage run --branch --include='*/app/domain/crear_proyecto.py' -m unittest discover -s tests -p 'test_validar_informacion_inicial.py' -k cp_001 -k cp_002 -k cp_003 -v
../.local/cu01-venv/Scripts/python.exe -m coverage report -m
../.local/cu01-venv/Scripts/python.exe -m coverage json --pretty-print -o ../.local/cu001-estructural-coverage.json
../.local/cu01-venv/Scripts/python.exe -m unittest discover -s tests -p 'test_validar_informacion_inicial.py' -k cp_004 -v
```

| Ejecución | Evidencia de `unittest` | Salida |
| --- | --- | ---: |
| CP-001 a CP-003 antes del cambio | `Ran 3 tests in 0.007s` · `FAILED (failures=1)` | 1 |
| CP-001 a CP-003 con cobertura | `Ran 3 tests in 0.009s` · `OK` | 0 |
| CP-004 aislado | `Ran 1 test in 0.004s` · `OK` | 0 |

## Cubrimiento estructural

### Medición instrumental

El informe JSON de coverage.py identifica `CtrCrearProyecto._validar_informacion_inicial` dentro de `app/domain/crear_proyecto.py`. Los resultados proceden exclusivamente de CP-001, CP-002 y CP-003.

| Alcance | Líneas ejecutables | Ramas | Cobertura combinada |
| --- | ---: | ---: | ---: |
| Método seleccionado | 22/22 (100 %) | 16/16 (100 %) | 100 % |
| Archivo `crear_proyecto.py` | 49/90 (54,44 %) | 16/34 (47,06 %) | 52,42 % |

En el método, el JSON registró listas vacías para `missing_lines` y `missing_branches`. En el archivo quedaron sin cubrir las líneas 44–46, 52–60 y 65–100, correspondientes a otros métodos de la controladora. El reporte de consola redondeó la cobertura combinada del archivo a 52 %. La comparación con CS, CF y CC se obtiene del grafo del TFI y de los recorridos que siguen las entradas probadas. Coverage.py mide líneas y transiciones de Python. Su informe carece de un indicador directo de los tres criterios de Cristiá y de los valores internos de las expresiones que el CFG trata como indivisibles.

### Correspondencia con el diseño del TFI

El CFG tiene 23 nodos, 30 flechas, 14 sentencias básicas y 8 condiciones de control con 16 valores de verdad. Se trazaron los recorridos de las entradas ejecutadas en el conjunto mínimo.

| Caso | Recorrido por los nodos | Sentencias |
| --- | --- | --- |
| CP-001 | 1 → 2 → 3 → 6 → 7 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → 17 → 19 → 20 → 19 → 20 → 19 → 20 → 19 → 22 → 23 | S1, S2, S4, S6, S7, S8, S9, S10, S14 |
| CP-002 | 1 → 2 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → 15 → 16 → 19 → 20 → 21 → 19 → 20 → 21 → 19 → 20 → 21 → 19 → 22 → 23 | S1, S3, S4, S5, S6, S7, S8, S10, S11, S13, S14 |
| CP-003 | 1 → 2 → 4 → 6 → 7 → 9 → 10 → 11 → 12 → 14 → 15 → 17 → 18 → 19 → 20 → 19 → 20 → 19 → 20 → 19 → 22 → 23 | S1, S4, S6, S7, S8, S10, S12, S14 |

| Condición | Verdadero | Falso |
| --- | --- | --- |
| C1. Nombre vacío al recortar espacios | CP-001 | CP-002, CP-003 |
| C2. Nombre mayor que 120 caracteres | CP-002 | CP-003 |
| C3. Exceso de adjuntos | CP-002 | CP-001, CP-003 |
| C4. Información insuficiente | CP-001 | CP-002, CP-003 |
| C5. Exceso de URLs | CP-002 | CP-001, CP-003 |
| C6. Alguna URL excede la longitud máxima | CP-003 | CP-001 |
| C7. Hay otro elemento en el `for` | CP-001, CP-002, CP-003, tres veces en cada caso | CP-001, CP-002, CP-003, al agotar el bucle |
| C8. El campo supera su longitud máxima | CP-002 | CP-001, CP-003 |

| Criterio de Cristiá | Cubrimiento previsto | Cubrimiento por análisis de los recorridos |
| --- | ---: | ---: |
| CS, sentencias | 14/14 | 14/14 |
| CF, flechas | 30/30 | 30/30 |
| CC, valores de verdad y flechas | 16/16 y 30/30 | 16/16 y 30/30 |

La colección constante tiene tres elementos. El recorrido que saldría del bucle en la primera evaluación de C7 es infactible. La flecha 19 → 22 se recorre al finalizar la tercera iteración de cada caso. CP-004 comprueba la inclusión de los límites en un caso satisfactorio y queda fuera del cálculo del conjunto mínimo.

### Diferencias detectadas

El PNG adjunto repite dos identificadores de sentencias. La flecha **21 → 19**, «Registrar error de longitud del campo», figura como S10 y corresponde a **S13** en la matriz escrita. La flecha **22 → 23**, «Retornar resultado de validación», figura como S11 y corresponde a **S14**. Los recorridos y tablas de este informe usan los identificadores de la matriz. La diferencia se limita a los rótulos.

## Regresión del backend

La API se ejecutó con IA simulada sobre PostgreSQL 16.13, revisión de Alembic `0010`, y un directorio privado de archivos de pruebas. Se verificó con `/health/db` que el servidor usaba `drawy_cu001_estructural_6c27`. Las pruebas de persistencia se habilitaron con `DRAWY_TEST_PERSISTENCIA=1` y el OCR real usó Tesseract 5.5.3 con los datos `spa+eng`.

Para reproducir la preparación, desde la raíz se inició el contenedor existente con `docker compose start --wait postgres` y se creó una base específica con `docker compose exec -T postgres sh -c 'createdb -U "$POSTGRES_USER" drawy_cu001_estructural_6c27'`. En `backend/`, se apuntó `UV_PROJECT_ENVIRONMENT` al entorno `../.local/cu01-venv` y `POSTGRES_DB` a la base de pruebas. Se usó `uv run --no-sync --env-file ../.env alembic upgrade head` y `uv run --no-sync --env-file ../.env python -m app.seed_demo` con una contraseña específica de la prueba. Para iniciar la API se usaron `DRAWY_IA_MODO=simulado`, `DRAWY_DOCUMENTOS_DIR=.local/cu001-estructural-documentos` y `FRONTEND_ORIGIN=http://127.0.0.1:3017`.

```powershell
../.local/cu01-venv/Scripts/python.exe -m uvicorn app.main:app --env-file ../.env --host 127.0.0.1 --port 8017 --no-access-log
```

En la terminal de pruebas se usaron la misma base y contraseña, `DRAWY_TEST_API_URL=http://127.0.0.1:8017`, el mismo `FRONTEND_ORIGIN` que la API y las rutas locales `DRAWY_TESSERACT_CMD` y `DRAWY_TESSDATA_DIR`.

```powershell
uv run --no-sync --env-file ../.env python -m unittest discover -s tests -p 'test_*.py' `
  -k test_acceso_http -k test_sesiones -k test_contexto -k test_documentos `
  -k test_lector_web -k test_proyectos_http -k test_confirmacion_db `
  -k test_almacenamiento_archivos -k test_adaptador_pydantic_ai -v
uv run --no-sync --env-file ../.env python -m unittest discover -s tests -v
```

| Ejecución final | Evidencia de `unittest` | Aprobadas | Fallidas | Omitidas | Salida |
| --- | --- | ---: | ---: | ---: | ---: |
| Regresión de CU-001 y dependencias compartidas | `Ran 62 tests in 27.031s` · `OK` | 62 | 0 | 0 | 0 |
| Suite completa del backend | `Ran 81 tests in 64.731s` · `OK` | 81 | 0 | 0 | 0 |

En ambas corridas pasaron `test_pdf_escaneado_se_reconoce_con_tesseract_local` y `test_hace_rollback_de_las_tres_entidades_y_reintenta_sin_analizar`. La suite completa también ejecutó los cuatro casos nuevos y las pruebas de conversaciones, créditos, propuestas y referencias visuales.

En la primera ejecución, la comprobación CORS devolvió HTTP 400 porque el cliente de pruebas y la API usaban puertos de origen distintos. Se igualó `FRONTEND_ORIGIN` en ambos procesos y se repitieron las dos corridas completas.

## Verificación del frontend

Desde `frontend/` se usó la copia local de pnpm 10.30.0 con Node.js 24.15.0 y Vite 8.4.0. La compilación incluyó `tsc --noEmit`. Se sirvió la salida compilada en un puerto de pruebas.

```powershell
$env:VITE_API_URL = 'http://127.0.0.1:8017'
node 'C:/Users/franc/AppData/Local/node/corepack/v1/pnpm/10.30.0/bin/pnpm.cjs' run build --outDir ../.local/cu001-estructural-dist
node --test tests/ndjson.test.mjs
node node_modules/vite/bin/vite.js preview --outDir ../.local/cu001-estructural-dist --host 127.0.0.1 --port 3017 --strictPort --bypass-lock
```

Con los servicios de prueba activos, se ejecutó desde la raíz un ensayo local en Chrome 158.0.8127.108 con Playwright.

```powershell
$env:DRAWY_QA_PLAYWRIGHT = 'C:/Users/franc/AppData/Local/npm-cache/_npx/31e32ef8478fbf80/node_modules/playwright'
node .local/cu001-estructural-browser.cjs
```

| Comprobación | Evidencia observada | Estado |
| --- | --- | --- |
| TypeScript y Vite | `tsc --noEmit` y compilación de producción con 24 módulos procesados. Salida 0 en la compilación. | Aprobada |
| Suite existente de NDJSON | 2 pruebas aprobadas, 0 fallidas y 0 omitidas. | Aprobada |
| Organización | 1500 aceptados y 1501 bloqueados con «Ingresá hasta 1500 caracteres.». El valor ingresado se conservó. | Aprobada |
| Redes sociales | 500 aceptados y 501 bloqueados con «Ingresá hasta 500 caracteres.». El valor ingresado se conservó. | Aprobada |
| Competidores | 1000 aceptados y 1001 bloqueados con «Ingresá hasta 1000 caracteres.». El valor ingresado se conservó. | Aprobada |
| Envío con los tres límites exactos | HTTP 204 en la validación, HTTP 200 al generar y vista previa visible. | Aprobada |
| Peticiones directas con los tres campos excedidos | HTTP 422 y los tres mensajes exactos en cada ruta, tanto al validar como al generar. | Aprobada |

Para cada campo se probó texto con emojis. El navegador registró cero solicitudes de validación o generación durante los intentos con exceso. Al corregir los valores al límite, el mismo formulario envió las dos solicitudes esperadas. El ensayo terminó con código 0 y cubrió Chrome de escritorio con la API local y el proveedor simulado.
