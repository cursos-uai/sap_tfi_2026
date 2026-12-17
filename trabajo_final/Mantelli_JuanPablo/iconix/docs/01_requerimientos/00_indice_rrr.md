# M1 — Revisión de Requerimientos (RRR)

> **Milestone ICONIX 1:** Asegurar que los casos de uso, el modelo de dominio y los prototipos capturan los requerimientos funcionales del cliente.  
> Fuente: Apunte ICONIX v0.2, sección *4. Milestone 1: Revisión de Requerimientos*.

---

## Contenido de esta fase

| # | Documento | Descripción |
|---|-----------|-------------|
| 1 | [Contexto y alcance](./01_contexto_y_alcance.md) | Problema, objetivos, alcance IN/OUT |
| 2 | [Actores](./02_actores.md) | Actores humanos y sistemas externos |
| 3 | [Requerimientos funcionales](./03_requerimientos_funcionales.md) | Qué debe hacer SiCheck (`REQ-FUN-xxx`) |
| 4 | [Requerimientos no funcionales](./04_requerimientos_no_funcionales.md) | Calidad, seguridad, despliegue (`REQ-NFUN-xxx`) |
| 5 | [Modelo de dominio v0](../02_modelo_dominio/modelo_dominio_v0.md) | Glosario y diagrama conceptual inicial |
| 6 | [Diagrama general de CU](../../diagrams/plantuml/d_cu_gen_001_casos_uso.puml) | Paquetes, actores (overview) |
| 6b | [CORE include/extend 5+5](../../diagrams/plantuml/d_cu_core_include_extend.puml) | Validar… / menú por cada CORE · [satélites](../03_casos_uso/cu_satelites_core_include_extend.md) |
| 7 | [Matriz de trazabilidad](./05_matriz_trazabilidad_req_cu.md) | REQ → CU (borrador) |
| 8 | [Prototipo GUI](../05_prototipos/prototipo_gui.md) | Storyboard / pantallas navegables |
| 9 | [Nota: req. del usuario](./06_nota_clasificacion_usuario.md) | Pendiente / opcional — no es taxonomía ICONIX del curso |
| 10 | [Nota: CORE Horas/extras](./07_nota_core_horas_extras.md) | ✅ cerrado — CU-SUP-005 + CDR · ver [`../00_core_tp.md`](../00_core_tp.md) |
| 11 | [Minuta de revisión con interesados](./08_minuta_revision_interesados.md) | Revisión de RRR y prototipo con socio y supervisor (videollamada) |

---

## Orden ICONIX (Parte 1)

Según el apunte, la definición de requerimientos sigue este orden:

1. **Requerimientos funcionales** — capacidades del sistema.
2. **Modelo de dominio inicial** — vocabulario común sin ambigüedades (~2 h).
3. **Requerimientos de comportamiento** — casos de uso escritos con el vocabulario del dominio.
4. **GUI storyboard / prototipo** — secuencia de pantallas por escenario.
5. **Milestone 1** — revisión con trazabilidad REQ ↔ CU ↔ dominio ↔ UI.

---

## Criterios de cierre M1 (checklist)

- [ ] Cada `REQ-FUN-xxx` tiene al menos un `CU-xxx` asociado (o está marcado como fuera de alcance).
- [ ] El modelo de dominio cubre ≥80 % de las abstracciones principales del dominio.
- [ ] Los actores del diagrama de CU coinciden con los definidos en actores.
- [ ] Existe prototipo GUI para los escenarios centrales (fichada, supervisión, configuración).
- [ ] Los CU se escribirán en **voz activa**, sustantivo-verbo-sustantivo, referenciando clases de dominio y boundaries por nombre.

---

## Identificadores

| Prefijo | Artefacto |
|---------|-----------|
| `REQ-FUN-` | Requerimiento funcional |
| `REQ-NFUN-` | Requerimiento no funcional |
| `CU-` | Caso de uso |
| `RN-` | Regla de negocio |
| `D-DOM-` | Diagrama de dominio |
| `D-CU-` | Diagrama de casos de uso |
| `UI-` | Pantalla / boundary (prototipo) |
