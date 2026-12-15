# Aeromentor — Trabajo Final de Ingeniería

- **Alumno:** Franco Pignatelli
- **Legajo:** B00064378-T1
- **Carrera:** Ingeniería en Sistemas Informáticos
- **Sede:** UAI Regional Rosario (campus 120)
- **Comisión:** Turno Noche, letra A

## Documento

- [Franco_Pignatelli_E3_02.04.pdf](Franco_Pignatelli_E3_02.04.pdf): documento final, versión 02.04 (388 páginas).
- [Franco_Pignatelli_E3_02.04.docx](Franco_Pignatelli_E3_02.04.docx): el mismo documento en formato editable.
- [seguimiento-checklist.md](seguimiento-checklist.md): recorrido de los 59 ítems del checklist del curso, con la sección y la figura del documento donde se cumple cada uno.
- [diagramas/](diagramas/): fuentes PlantUML de los diagramas del documento (casos de uso, dominio, robustez, actividad, entidad relación, secuencia, clases, patrones, arquitectura, bocetos y mapa de navegación) y el grafo de flujo de control de la prueba de caja blanca (`caja-blanca-cfg.dot`). Todos usan el estilo común `estilo.iuml`.

## Descripción de la versión

Tercera entrega por pull request. Corresponde a la versión 02.04 del documento, que profundiza el análisis del plan de negocios:

- Nueve modelos de análisis adaptados de Saporosi (2013) como diagramas propios, cada uno con la ubicación de Aeromentor: cultura del negocio y del producto (1.9), matriz de Yip (1.12), sistema global de riqueza (2.1), modelo competitivo de red (2.1.6), filtros de mercado (4.3), mapa vincular (6.3), niveles del producto (6.4.3), matriz de estrategias de precio (6.5.2) y escenario de alianzas (6.7.5).
- Alcance de la competencia precisado: se reconocen los sistemas de gestión existentes y se define el diferencial como la combinación de gestión, inteligencia artificial y criterios de las RAAC (2.1.6, 2.2.1 y 9.2).
- Contexto económico (2.1.6 y 2.1.7), alcance de la federación y convenios académicos (6.7.5) corregidos.
- Gráficos de negocio numerados del 1 al 13 y bibliografía actualizada. Las cifras del plan financiero y el capítulo 10 no cambian.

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

La 02.01 clasifica por categoría los requerimientos no funcionales y suma los de desempeño y de portabilidad, agrega las pruebas de los requerimientos no funcionales y de entorno con las que la matriz de trazabilidad queda completa, y documenta las alternativas, los beneficios y los costos de cada patrón de diseño. La 02.02 registra en la tabla «Revisiones» de la ficha de seguimiento la revisión de interesados de la 02.01: el Jefe de Instructores del Círculo de Aviación revisó el prototipo, los casos de uso y los requerimientos, y un ingeniero en sistemas revisó el diseño; los dos la aprobaron sin observaciones.

El sistema está desplegado en https://aeromentor.com.ar.
