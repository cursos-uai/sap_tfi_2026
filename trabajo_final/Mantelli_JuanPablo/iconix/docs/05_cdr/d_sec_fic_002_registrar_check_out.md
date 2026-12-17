# D-SEC-FIC-002 — Diagrama de secuencia (CDR)

> **CU:** [CU-FIC-002](../03_casos_uso/cu_fic_002_registrar_check_out.md) · **Deriva de:** [D-ROB-FIC-002](../04_pdr/d_rob_fic_002_registrar_check_out.md)  
> **Diagrama:** [`d_sec_fic_002_registrar_check_out.puml`](../../diagrams/plantuml/d_sec_fic_002_registrar_check_out.puml)

**Mismos objetos que el ROB:** boundaries `UI-FIC-FICHADA` · `UI-FIC-CHECKOUT` · `UI-FIC-ERROR-RADIO` · `UI-LOGIN` · controls `ValidarSesion` · `RegistrarCheckOut` · `ValidarUbicacionGPS` · entities Usuario · AsignacionSede · Sede · Fichada · **Jornada**.

Includes AUTH + GPS · sin facial · Chain en control (detalle PAT).

## Siguiente

→ [D-CLA-FIC-002](./d_cla_fic_002_registrar_check_out.md)
