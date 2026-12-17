# Trabajo Final — Mantelli, Juan Pablo

- **Alumno:** Mantelli, Juan Pablo
- **Carrera:** Ingeniería en Sistemas Informáticos — UAI
- **Comisión:** Turno Noche (TN) — SAP-TFI-2026
- **Proyecto:** SiCheck (Sicorp S.R.L.) — control de asistencia con geocerca GPS y verificación facial

## Documento

- [ISI-TFI-TN-Mantelli_Juan_Pablo.pdf](ISI-TFI-TN-Mantelli_Juan_Pablo.pdf): plan completo (capítulos 1–10), negocios y solución tecnológica. Versión 1.0 entregada el 17/12/2026 (197 páginas).
- [seguimiento-checklist.md](seguimiento-checklist.md): recorrido de los 59 ítems del checklist del curso, con la sección y la figura del documento donde se cumple cada uno.

## Pack técnico ICONIX

- [iconix/](iconix/): documentación y diagramas usados en el capítulo 10 y en el Atlas.
  - `docs/` — requerimientos, modelo de dominio, casos de uso, CDR, V&V, arquitectura, prototipos.
  - `diagrams/plantuml/` — fuentes PlantUML (robustez, secuencia, clases, arquitectura, patrones).
  - `diagrams/cfg/` — grafos de flujo de control (caja blanca) y generador.

No se incluye el código de producción ni credenciales. El material de cátedra (apunte ICONIX) tampoco se redistribuye aquí.

## Enlaces

- **Atlas ICONIX (navegable):** https://sicheck.sicorpsrl.com.ar/atlas/
- **Aplicación:** https://sicheck.sicorpsrl.com.ar/

## Descripción de la versión

Versión 5 de la entrega (este pull request). PDF 197 páginas y checklist realineado:

- Diagramas PlantUML regenerados sin corte (CORE en 2 partes; SEC-SUP-005 en 4 partes; leyendas completas).
- D-CLA con atributos privados y operaciones; nota Parnas.
- Título del modelo de dominio sin «v0»; notas internas quitadas del diagrama general de CU.
- Capítulos 1–9: plan de negocios. Capítulo 10: solución tecnológica ICONIX (5 CU CORE).
- Prototipo GUI y evidencia de pruebas referenciados desde el Atlas.
