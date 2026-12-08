# SiCheck — Documentación ICONIX (TP SAP-TFI-2026)

**Autor:** Juan Pablo Mantelli  
**Carrera:** Ingeniería en Sistemas · Universidad Abierta Interamericana (UAI)  
**Materia / curso:** SAP-TFI-2026  
**Metodología:** ICONIX (Apunte de cátedra v0.2, material de la materia)

**Proyecto:** SiCheck — sistema de control de asistencia laboral para empresas que envían personal a **sedes de cliente** (plantas, fábricas, obras, talleres). Combina fichada móvil con **geocerca GPS** y **verificación facial** en el check-in, tablero operativo del día, cálculo de horas / pre-liquidación, corrección de anomalías y canales adicionales (kiosco, consulta vía asistente MCP).

**Referencia del curso:**
- [README sap_tfi_2026](https://github.com/cursos-uai/sap_tfi_2026/blob/main/README.md)
- [Checklist del TP](https://cursos-uai.github.io/sap_tfi_2026/checklist.html)

---

## Milestones ICONIX

> **Nota sobre la letra “M”:** en este Atlas, **M1–M3** son hitos de la metodología ICONIX (RRR / PDR / CDR). En el **plan de negocios** la **M siempre indica meses** del año 1 (M1–M12): igual en el Gantt del plan de acción, en el §5.2 (p. ej. “mes 2”, “mes 5”, “mes 6”) y en el §8.1. No confundir con los M1–M3 de ICONIX.

| Milestone | Fase | Estado |
|-----------|------|--------|
| **M1 — RRR** | Revisión de Requerimientos | ✅ CU especificados (28/28; incl. KIO + MCP + SUP-006) |
| **M2 — PDR** | Revisión del Diseño Preliminar (robustez) | ✅ **5 CORE** (FIC-001/002, SUP-001/005/006) |
| **M3 — CDR** | Revisión Crítica del Diseño (secuencia + clases + patrones) | ✅ **5 CORE** · PAT: Adapter facial · Chain · Strategy estado · Adapter export · **Command** |
| **V&V** | Testing y evidencias (caja blanca) | ✅ **5 CORE** · [`docs/06_vv/`](./docs/06_vv/00_indice_vv.md) · **165 pytest** |

---

## Estructura de la documentación

```
deploy/iconix/
├── README.md                          ← este archivo
├── docs/
│   ├── 00_core_tp.md                  ← lista oficial CORE (5 CU)
│   ├── 00_guia_patrones_estudio.md    ← defensa oral: Adapter / Chain / Strategy / Command
│   ├── 05_cdr/00_patrones_cristia.md  ← fichas formales (Cristiá 2015: Pattern/based on/because/where)
│   ├── 01_requerimientos/             ← M1: RRR (+ matriz REQ↔CU)
│   ├── 02_modelo_dominio/             ← M1: glosario + DOM overview + 1 DOM por CORE
│   ├── 03_casos_uso/                  ← M1: specs CU + satélites include/extend
│   ├── 04_pdr/                        ← M2: robustez (5 CORE)
│   ├── 05_cdr/                        ← M3: secuencia / clases / patrones
│   ├── 05_prototipos/                 ← referencia al prototipo HTML
│   ├── 06_vv/                         ← V&V: tests + evidencias (5 CORE)
│   └── 07_arquitectura/               ← estilo Cristiá C/S 3 capas (D-ARQ-001) + despliegue (D-ARQ-002)
└── diagrams/
    └── plantuml/                      ← fuentes .puml (+ SVG/PNG renderizados)
```

---

## Cadena de trazabilidad (checklist del curso)

```
REQ → CU → DOM → UI → ROB → SEC → CLA → PAT → TEST
```

Cada artefacto posterior debe poder señalar su origen en el anterior.  
**Arquitectura** (C/S 3 capas) es transversal: [`docs/07_arquitectura/d_arq_001_cliente_servidor_capas.md`](./docs/07_arquitectura/d_arq_001_cliente_servidor_capas.md).

**CORE (5 CU):** ver [`docs/00_core_tp.md`](./docs/00_core_tp.md).

```
REQ-FUN-023 → CU-FIC-001 → D-DOM-FIC-001 → … → D-PAT-FIC-001 (Adapter Face + Chain) → TEST ✅
REQ-FUN-024 → CU-FIC-002 → D-DOM-FIC-002 → … → D-PAT-FIC-002 (Chain · showcase) → TEST ✅
REQ-FUN-040 → CU-SUP-001 → D-DOM-SUP-001 → … → D-PAT-SUP-001 (Strategy estado) → TEST ✅
REQ-FUN-046 → CU-SUP-005 → D-DOM-SUP-005 → … → D-PAT-SUP-005 (Adapter export) → TEST ✅
REQ-FUN-084 → CU-SUP-006 → D-DOM-SUP-006 → … → D-PAT-SUP-006 (Command) → TEST ✅
```
