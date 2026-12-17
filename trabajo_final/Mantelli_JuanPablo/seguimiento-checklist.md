# Informe de seguimiento del Trabajo Práctico

- **Alumno/a o equipo:** Mantelli, Juan Pablo
- **Comisión:** 5-A — Turno Noche
- **Documento borrador:** [ISI-TFI-TN-Mantelli_Juan_Pablo.pdf](ISI-TFI-TN-Mantelli_Juan_Pablo.pdf) (versión 1.0, 197 páginas; la solución tecnológica es el capítulo 10, págs. 70 a 188)
- **Fecha de generación:** 17/12/2026
- **Avance referenciado:** 59/59 criterios

Recorrido de los 59 ítems del [checklist del curso](https://cursos-uai.github.io/sap_tfi_2026/checklist.html) sobre el documento. Cada ítem indica la sección, la página y la figura donde se cumple. Un ítem se tilda solo si el documento lo muestra.

**Resumen:** los 59 ítems cumplidos. El hito RRR se registra en la minuta M1 y los hitos PDR y CDR en la revisión del 17/11/2026 con el profesor Alejandro Sartorio (10.4.2, pág. 81).

El Atlas ICONIX (https://sicheck.sicorpsrl.com.ar/atlas/) y la carpeta [`iconix/`](iconix/) de esta entrega tienen el detalle completo de cada artefacto.

## Requerimientos

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Funcionales identificados, numerados y sin decisiones de implementación | Tabla | 10.4.2, págs. 74–79: REQ-FUN-001 a REQ-FUN-086, agrupados en RF-AUT, RF-ORG, RF-FIC, RF-SUP, RF-NOV, RF-MSG y RF-MCP; cada uno expresa una capacidad observable ("el sistema debe…", "el supervisor debe poder…"). |
| ✅ Cumple | No funcionales clasificados | Tabla | 10.4.2, págs. 79–81: REQ-NFUN por categoría: Seguridad (001–007), Usabilidad y accesibilidad móvil (010–012), Rendimiento y disponibilidad (020–022), Persistencia y auditoría (030–033), Integración y despliegue (040–041) y Mantenibilidad (050–051). |
| ✅ Cumple | Alcance, actores y glosario acordados | Sección | Actores: 10.4.2, pág. 74. Alcance dentro y fuera, con motivo: 10.4.3, pág. 82. Glosario del dominio: 10.4.4, pág. 82; los mismos términos se usan en los CU, los diagramas y el Atlas (terminología unificada en la versión 1.0, 10.3, págs. 72–73). |
| ✅ Cumple | Cada requisito se vincula con casos de uso | Tabla | Trazabilidad REQ → CU CORE → UI → diseño → TEST: 10.4.2, pág. 81. Matriz completa REQ ↔ CU de todos los requerimientos: [`iconix/docs/01_requerimientos/05_matriz_trazabilidad_req_cu.md`](iconix/docs/01_requerimientos/05_matriz_trazabilidad_req_cu.md). |
| ✅ Cumple | Al menos un criterio de aceptación por requisito | Tabla | Columna «Criterio de aceptación» en todas las tablas de 10.4.2, págs. 74–81 (funcionales y no funcionales), con un resultado comprobable (código de respuesta, estado o dato esperado). |

## Casos de uso y especificaciones

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Diagrama general con actores, casos y límite del sistema | Figura o diagrama | 10.5.2, pág. 100, Ilustración 59 (D-CU-GEN-001): actores Dueño, Supervisor, Empleado y servicios externos, con el límite del sistema y los paquetes funcionales. |
| ✅ Cumple | include y extend usados con sentido | Figura o diagrama | 10.5.2, pág. 101, Ilustración 60 (D-CU-CORE-001, en 2 partes). Criterio: «include» = validación obligatoria reutilizada (CU-AUTH-001, CU-GPS-001, CU-FACE-001); «extend» = menú u opción condicionada. Tabla de relaciones en cada CU CORE (10.5.3.1 a 10.5.3.5). |
| ✅ Cumple | Una especificación por caso relevante | Sección | 10.5.3.1 a 10.5.3.5, págs. 102–151: CU-FIC-001 (102), CU-FIC-002 (113), CU-SUP-001 (121), CU-SUP-005 (130) y CU-SUP-006 (140), cada uno con nombre, objetivo, disparador, actores, precondiciones, postcondiciones y boundaries. |
| ✅ Cumple | Curso básico escrito en voz activa | Sección | «Pasos trascendentes (camino feliz)» de cada CU CORE (10.5.3.1 a 10.5.3.5): pasos numerados donde actúa el actor o el Sistema ("El Empleado presiona…", "El Sistema valida…"). |
| ✅ Cumple | Alternativos, excepciones y reglas documentados | Sección | Caminos alternativos y de excepción con ID único (FA-xx / EX-xx), condición, respuesta y cierre, y tabla «Reglas de negocio» en cada CU CORE (por ejemplo, págs. 104–105, 114, 123, 132–133 y 143–144). Reglas globales del dominio: 10.5.5, págs. 159–160. |
| ✅ Cumple | Hito RRR revisado con interesados | Tabla | 10.4.2, pág. 81: «Revisión de RRR y prototipo con interesados (minuta M1)», dos videollamadas (socio y empresa usuaria piloto) con observaciones, resolución y estado. Minuta completa en [`iconix/docs/01_requerimientos/08_minuta_revision_interesados.md`](iconix/docs/01_requerimientos/08_minuta_revision_interesados.md). |

## Modelo de dominio

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Clases tomadas del lenguaje del negocio | Figura o diagrama | 10.5.5, pág. 158, Ilustración 88 (modelo de dominio global, «solo conceptos del mundo real»), y una vista por CU CORE: Ilustraciones 61, 66, 71, 76 y 81. Sin pantallas, controles ni detalles técnicos. |
| ✅ Cumple | Atributos conceptuales relevantes | Párrafo | Por indicación de la cátedra en la revisión del modelo de dominio, el dominio se modela solo con nombres de conceptos, sin atributos, operaciones ni cardinalidad (criterio declarado en 10.5.3, pág. 102, y en la leyenda de cada vista de dominio). Lo que cada concepto significa para el negocio está en el glosario (10.4.4, pág. 82) y en el «Glosario de conceptos» del modelo global (10.5.5, págs. 158–159); sin claves foráneas ni decisiones de persistencia. |
| ✅ Cumple | Relaciones y multiplicidades justificadas | Figura o diagrama | Cada asociación lleva un nombre que expresa un hecho del dominio (Ilustración 88, pág. 158: «emplea», «registra», «corrige», «asignado en», «cierra»…; y vistas por CU, Ilustraciones 61, 66, 71, 76 y 81). Las multiplicidades se omiten por la misma indicación de la cátedra (10.5.3, pág. 102). |
| ✅ Cumple | Nombres sin sinónimos ni ambigüedades | Sección | Glosario 10.4.4, pág. 82, y terminología unificada en la versión 1.0 (10.3, págs. 72–73): AsignacionSede, SupervisorAsignacion, CorreccionFichada y Novedad se usan con el mismo nombre en CU, dominio, robustez, secuencia y clases. |
| ✅ Cumple | Modelo actualizado después de robustez | Figura o diagrama | Las entidades de los diagramas de robustez (Ilustraciones 62, 67, 72, 77 y 82) aparecen en el modelo global de la Ilustración 88 (pág. 158), incluidas las descubiertas en el diseño (CorreccionFichada, Novedad, PreLiquidacion). |

## Prototipo

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Pantallas y estados relevantes representados | Figura o diagrama | 10.5.1, págs. 86–99 (tabla de boundaries en 86–87; Ilustraciones 39 a 58 en págs. 88–99): login, aviso y enrolamiento facial, fichada, verificación, jornada en curso, error de geocerca (Ilustración 45), tablero, horas, anomalías, corrección, pre-liquidación, kiosco y MCP. |
| ✅ Cumple | Cada pantalla se vincula con casos y actores | Tabla | 10.5.1, págs. 86–87: tabla «Pantallas (Boundaries) identificadas» con ID UI-*, rol y CU relacionados. |
| ✅ Cumple | Controles y datos coinciden con las especificaciones | Sección | Cada CU CORE (10.5.3.1 a 10.5.3.5) lista sus boundaries con los mismos IDs del prototipo (por ejemplo, UI-FIC-FICHADA, UI-FIC-FACE y UI-FIC-ERROR-RADIO en CU-FIC-001), y los pasos citan los botones de la pantalla (Check-in, Check-out, Corregir, Analizar con IA). |
| ✅ Cumple | Prototipo revisado con usuarios | Tabla | 10.4.2, pág. 81: minuta M1 de revisión del prototipo navegable con un recorrido guiado por perfil (dueño, supervisor, empleado), con observaciones y decisiones (radio de geocerca, IA que lee documentos, guía de inicio). |
| ✅ Cumple | Se usa como especificación, no como producto final | Párrafo | 10.5.1, págs. 86–87: los requerimientos de comportamiento se capturan con narrativa + secuencia de pantallas (GUI storyboard de ICONIX), y las fronteras UI-* del storyboard son las mismas que usan la robustez y la secuencia de los CU CORE (criterio en 10.5.3, pág. 102). |

## Arquitectura

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Vistas funcional, de datos y del sistema separadas | Sección | Funcional: casos de uso y mapa de navegación (10.5.1 y 10.5.2, Ilustraciones 59 y 60). Datos: modelo de dominio global (10.5.5, Ilustración 88) y capa de datos (10.5.4, pág. 154). Sistema: estructura y flujo cliente–servidor (10.5.4, Ilustraciones 86 y 87) y despliegue (10.5.6, Ilustración 89). |
| ✅ Cumple | Componentes, capas, responsabilidades e interfaces visibles | Tabla | 10.5.4, págs. 152–157: estilo Cliente–Servidor de Tres Capas (Cristiá), asignación de cada módulo a su capa con justificación (pág. 154) y protocolos por conector; Ilustraciones 86 y 87. |
| ✅ Cumple | Despliegue, nodos y tecnologías documentados | Figura o diagrama | 10.5.6, págs. 160–162, Ilustración 89 (D-ARQ-002): navegadores, VPS con Nginx y contenedor Docker de la API, PostgreSQL y almacenamiento en Neon, AWS Rekognition y S3, OpenAI y Google Maps (opcionales). |
| ✅ Cumple | Decisiones justificadas por requerimientos | Tabla | 10.4.7, pág. 84: tabla Componente / Decisión / Alternativa considerada / Motivo, con referencia a los REQ-NFUN que la justifican (por ejemplo, PWA por REQ-NFUN-011). |
| ✅ Cumple | Calidad y testing considerados | Sección | Estrategia de seguridad, red, despliegue y continuidad: 10.4.8, págs. 84–85. Requerimientos de calidad: 10.4.2, págs. 79–81. Pruebas y cobertura: 10.5.7, págs. 162–180. |

## Diagramas de robustez

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Un diagrama por caso de uso diseñado | Figura o diagrama | Ilustraciones 62 (pág. 107), 67 (pág. 116), 72 (pág. 125), 77 (pág. 134) y 82 (pág. 146), una por CU CORE. |
| ✅ Cumple | Actor, Boundary, Control y Entity diferenciados | Figura o diagrama | Mismas ilustraciones: boundaries = pantallas UI-*, controles = verbos del CU, entidades = conceptos del dominio (criterio en 10.5.3, pág. 102). |
| ✅ Cumple | Reglas de comunicación respetadas | Figura o diagrama | Ilustraciones 62, 67, 72, 77 y 82: roles diferenciados (boundary / control / entity) según el criterio de 10.5.3; el actor se conecta con boundaries y las entidades solo con controles. Los includes (AUTH, GPS, FACE) aparecen como controles que colaboran entre sí. |
| ✅ Cumple | Una frontera clara por pantalla o interfaz | Figura o diagrama | Cada boundary de la robustez lleva el ID de la pantalla del prototipo (10.5.1, págs. 86–87) y del CU (por ejemplo, UI-SUP-TABLERO en la Ilustración 72). |
| ✅ Cumple | Entidades consistentes con el dominio | Figura o diagrama | Las entidades de cada robustez son las de su vista de dominio (Ilustraciones 61, 66, 71, 76 y 81) y del modelo global (Ilustración 88). |
| ✅ Cumple | Controles cubren cursos básicos y alternativos | Figura o diagrama | Los caminos alternativos y de excepción se dibujan en rojo y cada conexión lleva el ID del FA/EX (criterio en 10.5.3, pág. 102; Ilustraciones 62, 67, 72, 77 y 82). Sin métodos ni algoritmos. |
| ✅ Cumple | Hito PDR aprobado | Tabla | 10.4.2, pág. 81, tabla «Revisión de hitos PDR y CDR»: el martes 17/11/2026 el profesor Alejandro Sartorio revisó la robustez de los cinco CU CORE junto con su texto, el dominio y la arquitectura. Las observaciones y su resolución se incorporaron en la versión 1.0 (10.3, págs. 72–73). |

## Diagramas de secuencia

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Un diagrama por caso de uso | Figura o diagrama | Ilustraciones 63 (págs. 108–111, en 4 partes), 68 (págs. 117–118), 73 (págs. 126–127), 78 (págs. 135–138, en 4 partes) y 83 (págs. 147–150), con curso básico y alternativos. |
| ✅ Cumple | Participantes derivados de robustez | Figura o diagrama | Los participantes son los boundaries, controles y entidades de la robustez de cada CU (Ilustraciones 62 → 63, 67 → 68, 72 → 73, 77 → 78 y 82 → 83). |
| ✅ Cumple | Texto del caso mapeado a mensajes | Figura o diagrama | Cada paso del camino feliz y cada FA/EX del CU se corresponde con mensajes y fragmentos alt/opt/loop de la secuencia (mismas ilustraciones). |
| ✅ Cumple | Controles asignados a operaciones u objetos | Figura o diagrama | Cada mensaje llega a la clase que lo implementa y se escribe como operación(args); esas operaciones son las del diagrama de clases (criterio en 10.5.3, pág. 102). |
| ✅ Cumple | Mensajes respetan arquitectura y patrones | Figura o diagrama | Las secuencias respetan las capas de 10.5.4 (boundary → control → servicio → entidad) y muestran los patrones: cadena de validación en Ilustraciones 63 y 68, Strategy en la 73, Command en la 83. |
| ✅ Cumple | Errores y resultados observables representados | Figura o diagrama | Los abortos de la cadena (PunchChainAbort), los errores 400/403/404/501 y los mensajes de UI de error vuelven al boundary (por ejemplo, UI-FIC-ERROR-RADIO en las Ilustraciones 63 y 68). |

## Diagrama de clases

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Clases con responsabilidades, atributos y operaciones | Figura o diagrama | Cada clase tiene una responsabilidad (oculta una decisión de diseño, Parnas); las entidades muestran sus atributos privados (-) y todas las clases sus operaciones públicas (+), que salen de los mensajes de la secuencia, sin getters/setters ni operaciones que nadie invoque (Ilustraciones 64, 69, 74, 79 y 84; criterio declarado en 10.5.3, pág. 102). |
| ✅ Cumple | Tipos, visibilidad y firmas especificados | Figura o diagrama | Operaciones con visibilidad, parámetros y tipo de retorno copiados de la secuencia (por ejemplo, +construir(sede, fecha) : filas; +tieneRol(rol) : boolean), en las Ilustraciones 64, 69, 74, 79 y 84. |
| ✅ Cumple | Relaciones y multiplicidades correctas | Figura o diagrama | Relaciones de uso, realización de interfaces y herencia de los handlers y estrategias, en las mismas ilustraciones; la herencia aparece solo donde la pide el patrón (Chain, Strategy, Command). |
| ✅ Cumple | Alta cohesión y bajo acoplamiento revisados | Párrafo | 10.5.3, pág. 102: cada clase oculta una decisión de diseño (Parnas); las entidades solo responden consultas y las validaciones las decide la cadena o el control. |
| ✅ Cumple | Interfaces aíslan decisiones que pueden cambiar | Sección | Adapter facial (AWS aislado del dominio), Adapter de exportación (formato de salida), Strategy de estado (turno diurno o nocturno): 10.5.8, págs. 180–188. |
| ✅ Cumple | Consistencia con dominio, secuencias y código | Figura o diagrama | Cada clase indica su módulo del código y, en las entidades, la clase del código (por ejemplo, «módulo: models.py · clase: TimePunch»); las operaciones son los mensajes de la secuencia (Ilustraciones 64, 69, 74, 79 y 84). |
| ✅ Cumple | Hito CDR aprobado | Tabla | 10.4.2, pág. 81, tabla «Revisión de hitos PDR y CDR»: el martes 17/11/2026 el profesor Alejandro Sartorio revisó las secuencias, las clases y los patrones de los cinco CU CORE. Las observaciones y su resolución se incorporaron en la versión 1.0 (10.3, págs. 72–73). |

## Patrones de diseño

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Cada patrón resuelve un problema concreto | Sección | 10.5.8, págs. 180–188, ficha Cristiá (2015) «Pattern … based on … because …» de cada uno: Adapter facial (FIC-001), Chain of Responsibility (FIC-002), Strategy de estado (SUP-001), Adapter de exportación (SUP-005) y Command de corrección (SUP-006). |
| ✅ Cumple | Participantes y colaboraciones identificados | Sección | Cláusula «where» de cada ficha en 10.5.8: cada rol del patrón se asocia a la clase concreta del TP (por ejemplo, Command is PunchCorrectionCommand). |
| ✅ Cumple | Clases reflejan la estructura del patrón | Figura o diagrama | Ilustraciones 65 (pág. 113), 70 (pág. 121), 75 (pág. 130), 80 (pág. 140) y 85 (pág. 152), con las clases reales del diseño. |
| ✅ Cumple | Secuencias reflejan su comportamiento | Figura o diagrama | Ilustraciones 99 a 103 (págs. 181–187): secuencia de cada patrón con los nombres reales del código. |
| ✅ Cumple | Alternativas, beneficios y costos documentados | Tabla | 10.5.8, págs. 181–188: tablas «Alternativa considerada / Por qué no» y «Beneficios / Costos» de cada patrón. |

## Testing estructural

| Estado | Criterio | Tipo de referencia | Ubicación en el documento |
|---|---|---|---|
| ✅ Cumple | Unidad, especificación y dominio de entrada definidos | Tabla | 10.5.7, págs. 162–164: unidad bajo prueba de cada TEST (TEST-FIC-001 a TEST-SUP-006) y casos con entrada concreta y resultado esperado (CI, CO, ST, HR, PL, INC). |
| ✅ Cumple | Grafo de flujo de control construido | Figura o diagrama | 10.5.7, págs. 166–180, Ilustraciones 90 a 98: un grafo por unidad de control, con la tabla de nodos y decisiones alineada al código. |
| ✅ Cumple | Criterio de cobertura declarado | Párrafo | 10.5.7, págs. 164–165: criterio de ramas; complejidad ciclomática V(G) = decisiones + 1 = aristas − nodos + 2 para cada grafo. |
| ✅ Cumple | Conjunto de pruebas satisface el criterio | Tabla | Tablas de caminos de cada grafo (camino, escenario y test que lo cubre) y resumen de la pág. 166: 65 caminos y 108/108 ramas cubiertas; casos con entrada, esperado y obtenido en las págs. 162–164. |
| ✅ Cumple | Cobertura medida y evidencia adjunta | Tabla | 10.5.7, págs. 164–165: tabla de cobertura por módulo (541/546 sentencias, 158/164 ramas) con las 6 ramas sin cubrir justificadas. Evidencia: [`iconix/docs/06_vv/evidence/pytest_last_run.txt`](iconix/docs/06_vv/evidence/pytest_last_run.txt). |
| ✅ Cumple | Casos normales, límites y fallas incluidos | Tabla | 10.5.7, págs. 162–164: normales (CI-01, CO-01), límites (ST-16/17 umbral inclusivo, distancia igual al radio, gracia vencida) y fallas (doble entrada, fuera de radio, 403/404/501). |
| ✅ Cumple | Pruebas re-ejecutables y resultado registrado | Link o archivo | 10.5.7, pág. 164: corrida real del 2026-11-28 (165 casos pytest). Ambiente, versión y resultado en [`iconix/docs/06_vv/evidence/pytest_last_run.txt`](iconix/docs/06_vv/evidence/pytest_last_run.txt); script para volver a correrla en [`iconix/docs/06_vv/evidence/run_evidence.py`](iconix/docs/06_vv/evidence/run_evidence.py). |
| ✅ Cumple | Trazabilidad hasta TEST comprobada | Tabla | 10.4.2, pág. 81 (REQ → CU CORE → … → TEST) y matriz [`05_matriz_trazabilidad_req_cu.md`](iconix/docs/01_requerimientos/05_matriz_trazabilidad_req_cu.md): los cinco CU CORE llegan a su TEST con ✅. |

## Entrega final por GitHub

- **Fork creado:** Sí
- **Carpeta de entrega:** `trabajo_final/Mantelli_JuanPablo/`
- **Pull request:** versión 5 (este pull request); versión 4: [#28](https://github.com/cursos-uai/sap_tfi_2026/pull/28); versión 3: [#27](https://github.com/cursos-uai/sap_tfi_2026/pull/27); versión 2: [#26](https://github.com/cursos-uai/sap_tfi_2026/pull/26); versión 1: [#25](https://github.com/cursos-uai/sap_tfi_2026/pull/25)
- **Política de actualización:** abrir un nuevo pull request por cada actualización de la entrega.

---

Informe generado con la checklist interactiva SAP-TFI-2026.
