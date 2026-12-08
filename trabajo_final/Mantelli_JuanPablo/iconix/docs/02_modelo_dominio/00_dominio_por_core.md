# Dominio por CU CORE (criterio oral)

> **1 diagrama de dominio por cada CU CORE.**  
> Solo elementos del **mundo real** del problema · cómo se relacionan.  
> **Sin** atributos · **sin** operaciones · **sin** cardinalidad.  
> Flechas **unidireccionales** (`→`), nunca `<->`.

El modelo completo con glosario sigue en [`modelo_dominio_v0.md`](./modelo_dominio_v0.md) (overview M1).

| CU | Diagrama |
|----|----------|
| CU-FIC-001 Check-in | [`d_dom_fic_001_registrar_check_in.puml`](../../diagrams/plantuml/d_dom_fic_001_registrar_check_in.puml) |
| CU-FIC-002 Check-out | [`d_dom_fic_002_registrar_check_out.puml`](../../diagrams/plantuml/d_dom_fic_002_registrar_check_out.puml) |
| CU-SUP-001 Tablero | [`d_dom_sup_001_ver_tablero_dia.puml`](../../diagrams/plantuml/d_dom_sup_001_ver_tablero_dia.puml) |
| CU-SUP-005 Horas / Pre-liq | [`d_dom_sup_005_consultar_horas_equipo.puml`](../../diagrams/plantuml/d_dom_sup_005_consultar_horas_equipo.puml) |
| CU-SUP-006 Anomalías | [`d_dom_sup_006_revisar_inconsistencias.puml`](../../diagrams/plantuml/d_dom_sup_006_revisar_inconsistencias.puml) |

### Conceptos por CORE (nombres)

| CORE | Conceptos |
|------|-----------|
| FIC-001 | Usuario, Legajo, AsignacionSede, Sede, Fichada |
| FIC-002 | Usuario, AsignacionSede, Sede, Fichada, Jornada |
| SUP-001 | SupervisorAsignacion, Usuario, AsignacionSede, Sede, Fichada, AsignacionTurno, Turno, Jornada, EstadoAsistencia |
| SUP-005 | Empresa, Contrato, Sede, Usuario, AsignacionSede, Turno, Fichada, Jornada, PreLiquidacion, PreLiquidacionLinea |
| SUP-006 | Usuario, Sede, AsignacionSede, Contrato, Fichada, CorreccionFichada, Novedad |
