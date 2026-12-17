# Documentación de patrones — estándar Cristiá (2015)

> Formato: FCEIA-UNR · Cristiá, M. (2015). *Estándar para documentar el uso de patrones de diseño*.  
> https://www.fceia.unr.edu.ar/ingsoft/patrones-doc.pdf  
> Ejemplo de cátedra: `sap_tfi_2026/docs/12_patrones_diseno/composite_bom.md`

Cada patrón CORE se documenta con la construcción:

`Pattern <nombre TP> based on <GoF> because … where … comments`

| CU | Pattern (nombre en SiCheck) | based on | Ficha |
|----|----------------------------|----------|-------|
| FIC-001 / FACE | AdaptadorIdentidadFacial | Adapter | [D-PAT-FIC-001](./d_pat_fic_001_adaptador_identidad_facial.md) |
| FIC-002 (+ check-in) | CadenaValidacionCheckOut | Chain of Responsibility | [D-PAT-FIC-002](./d_pat_fic_002_cadena_checkout.md) |
| SUP-001 | CalculadorEstadoAsistencia | Strategy | [D-PAT-SUP-001](./d_pat_sup_001_strategy_estado.md) |
| SUP-005 | ExportadorPreliquidacion | Adapter | [D-PAT-SUP-005](./d_pat_sup_005_adapter_export.md) |
| SUP-006 | ComandoCorreccionFichada | Command | [D-PAT-SUP-006](./d_pat_sup_006_comando_correccion_fichada.md) |

Guía oral (sin código): [00_guia_patrones_estudio.md](../00_guia_patrones_estudio.md).
