# AeroMentor — Trabajo Final de Ingeniería

- **Alumno:** Franco Pignatelli
- **Legajo:** B00064378-T1
- **Carrera:** Ingeniería en Sistemas Informáticos
- **Sede:** UAI Regional Rosario (campus 120)
- **Comisión:** Turno Noche, letra A

## Documento

- [ISIROS-TN-TFI-FrancoPignatelli.pdf](ISIROS-TN-TFI-FrancoPignatelli.pdf): documento final (389 páginas).
- [ISIROS-TN-TFI-FrancoPignatelli.docx](ISIROS-TN-TFI-FrancoPignatelli.docx): el mismo documento en formato editable.
- [ISIROS-TN-TFI-FrancoPignatelli-liviano.pdf](ISIROS-TN-TFI-FrancoPignatelli-liviano.pdf): el mismo documento en un PDF de 9 MB, con las imágenes en menor resolución, para abrirlo en el navegador.
- [seguimiento-checklist.md](seguimiento-checklist.md): recorrido de los 59 ítems del checklist del curso, con la sección y la figura del documento donde se cumple cada uno.
- [diagramas/](diagramas/): fuentes PlantUML de los diagramas del documento (casos de uso, dominio, robustez, actividad, entidad relación, secuencia, clases, patrones, bocetos y mapa de navegación), las figuras de arquitectura en SVG y el grafo de flujo de control de la prueba de caja blanca (`caja-blanca-cfg.dot`). Todos usan el estilo común `estilo.iuml`.

## Descripción de la versión

Séptima entrega por pull request: versión final con las dos correcciones de la última revisión:

- Bibliografía (Anexo III) en normas APA 6.ª edición: los libros con «Ciudad: Editorial», las fuentes web con «Recuperado de» antes de la URL, y leyes, decretos y resoluciones con un mismo formato. Saporosi (2013) es una edición del autor.
- Numeración del punto 10 consecutiva: 10.1 Documento visión (10.1.1 a 10.1.5) y 10.2 Descripción Global del Producto (10.2.1 a 10.2.9; los patrones de diseño pasan a ser el 10.2.5). Se actualizaron el índice, las referencias cruzadas del texto, la nota de los modelos de dominio (Figs. 11 a 15) y este recorrido del checklist.

El contenido, las cifras y la numeración de las figuras no cambian.

La versión 6 correspondía a la versión final del 16/12, con las últimas correcciones de la revisión:

- Sin la ficha de seguimiento ni la descripción del documento.
- Anexo IV nuevo, con las revisiones del prototipo, los requerimientos y el diseño, citado en 6.4.4.
- Archivo con el nombre que pide la cátedra.

El contenido, las cifras, las figuras y la numeración de las secciones no cambian.

La versión 5 correspondía a la 02.07:

- Nombre del producto unificado como AeroMentor en todo el documento: carátula, textos, tablas, epígrafes y Gráficos 1, 2, 3, 7, 9 y 10.
- Apellido revisado en la carátula y los encabezados.

La versión 4 correspondía a la 02.06. Respecto de la versión 3, cambiaron el plan de negocios y la arquitectura.

Plan de negocios (02.06):

- Resumen Ejecutivo en una carilla, en prosa y sin subtítulos, con los doce ítems de la guía.
- Cómo se llega a la meta de clientes de cada año (6.2), con zonas, equipo, presupuesto y el detalle del tercer año, y sus hitos (5.4).
- Estrategias que surgen del FODA (3.2), con el cuadro en una sola página (3.1).
- Altas del escenario optimista explicadas respecto del mercado factible (8.10), y alcance de la competencia, escuelas privadas y organización de la venta precisados.
- Citas de los modelos en 3.1, 3.2, 4.1, 4.4, 6.6.1, 6.7.3 y 6.7.6. Las cifras del plan no cambian.

Arquitectura de la solución (02.05), sección 10.2.6 rehecha según el catálogo de estilos arquitectónicos de Cristiá (2025):

- Arquitectura general (Fig. 94) como estructura física: el cliente, el servidor y sus capas lógicas, con los cuatro casos de uso core y el lazo MAPE-K integrado como componente del servidor.
- Un diagrama por estilo, con la notación del catálogo y su cuadro de referencias: invocación implícita (Fig. 95) y control de procesos, que es el lazo MAPE-K (Fig. 96). La vista del sistema (Fig. 97) usa los mismos nombres.
- Correspondencia de cada figura con el código, criterio de qué muestra la figura general y qué queda en otra vista, invariantes del estilo con sus deformaciones, distribución elegida y alternativas descartadas.
- Referencias a la arquitectura y al entorno unificadas en 5.1.1, 5.2.1, 6.4.1, 9.1, 10.1.3, 10.1.5 y 10.2.7, y Cristiá (2025) en la bibliografía. No cambia la numeración de las figuras ni las cifras del plan.

La versión 3 correspondía a la 02.04, que profundizó el análisis del plan de negocios:

- Nueve modelos de análisis adaptados de Saporosi (2013) como diagramas propios, cada uno con la ubicación de AeroMentor: cultura del negocio y del producto (1.9), matriz de Yip (1.12), sistema global de riqueza (2.1), modelo competitivo de red (2.1.6), filtros de mercado (4.3), mapa vincular (6.3), niveles del producto (6.4.3), matriz de estrategias de precio (6.5.2) y escenario de alianzas (6.7.5).
- Alcance de la competencia precisado: se reconocen los sistemas de gestión existentes y se define el diferencial como la combinación de gestión, inteligencia artificial y criterios de las RAAC (2.1.6, 2.2.1 y 9.2).
- Contexto económico (2.1.6 y 2.1.7), alcance de la federación y convenios académicos (6.7.5) corregidos.
- Gráficos de negocio numerados del 1 al 13 y bibliografía actualizada. Las cifras del plan financiero no cambiaron.

La versión 2 correspondía a la 02.03, que revisó el plan de negocios:

- Resumen Ejecutivo reescrito con los doce ítems que pide la guía (concepto, visión, enfoque estratégico, mercado, ventajas competitivas, recursos clave, fundamentos operacionales, modelo de ingresos, punto de equilibrio, rentabilidad, propuesta asociativa y requerimientos) y con sus cifras.
- Plan financiero rehecho sobre un único modelo: precios anclados al costo de una hora de vuelo de instrucción, gratuidades del video del Anexo II, cliente ancla con pago anticipado, monotributo vigente y sin endeudamiento. Incluye gráficos de caja acumulada, punto de equilibrio y escenarios; los cuatro escenarios (base, optimista y dos pesimistas) dan VAN positivo.
- Cinco fuerzas competitivas, síntesis del macroentorno (PESTEL), ranking de competidores y embudo de mercado (2.1.6, 2.1.7, 2.2.1 y 4.3).
- Factibilidades revisadas (9.1 a 9.4): datos de salud del certificado médico, régimen tributario vigente, encuadre del producto como apoyo a la decisión y coherencia con las piezas audiovisuales.
- Citas de los modelos utilizados, con su bibliografía en el Anexo III, y estado del producto actualizado (en producción desde el 10/11/2026).

La versión 1 correspondía a la 02.02. La 02.00 reorganizó la solución tecnológica (capítulo 10) según la guía vigente y el método ICONIX:

- Requerimientos en cinco tipos, con criterio de aceptación y matriz de trazabilidad REQ → CU → TEST.
- Cuatro casos de uso core con IA, especificados en 17 sub-casos: evaluación pre-vuelo (CU-001), planificación de navegación (CU-002), monitoreo del cumplimiento operativo como lazo MAPE-K (CU-003) y registro de certificaciones por lectura automática de documentos (CU-004).
- Modelo de dominio, prototipo (bocetos y capturas), robustez, actividad, secuencia, clases con ocultamiento de información, patrones de diseño (Composite, Observer, Strategy y MAPE-K por analogía), arquitectura en componentes y conectores, y modelo de datos con su diccionario.
- Casos de prueba de caja negra, prueba de caja blanca con cobertura medida, pruebas de los requerimientos no funcionales y de entorno, y auditoría de seguridad del backend.

La 02.01 clasifica por categoría los requerimientos no funcionales y suma los de desempeño y de portabilidad, agrega las pruebas de los requerimientos no funcionales y de entorno con las que la matriz de trazabilidad queda completa, y documenta las alternativas, los beneficios y los costos de cada patrón de diseño. La 02.02 registra la revisión de interesados de la 02.01, hoy en el Anexo IV: el Jefe de Instructores del Círculo de Aviación revisó el prototipo, los casos de uso y los requerimientos, y un ingeniero en sistemas revisó el diseño; los dos la aprobaron sin observaciones.

El sistema está desplegado en https://aeromentor.com.ar.
