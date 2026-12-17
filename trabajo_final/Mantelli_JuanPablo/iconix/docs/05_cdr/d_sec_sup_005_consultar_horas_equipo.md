# D-SEC-SUP-005 — Diagrama de secuencia (CDR)

> **CU:** [CU-SUP-005](../03_casos_uso/cu_sup_005_consultar_horas_equipo.md) · **Deriva de:** [D-ROB-SUP-005](../04_pdr/d_rob_sup_005_consultar_horas_equipo.md)  
> **Diagrama:** [`d_sec_sup_005_consultar_horas_equipo.puml`](../../diagrams/plantuml/d_sec_sup_005_consultar_horas_equipo.puml)

**Mismos objetos que el ROB:** `UI-SUP-HORAS` · `UI-LOGIN` · controls ValidarSesion · ConsultarHorasEquipo · CalcularHorasLiquidacion (política OvertimePolicy) · CerrarPreLiquidacion · MarcarPreLiquidacionRevisada · ExportarPreLiquidacion <<Adapter>> · entities DOM SUP-005 (Empresa · Jornada · PreLiquidacionLinea).  
<<extend>> Editar → SUP-006.

## Siguiente

→ [D-CLA-SUP-005](./d_cla_sup_005_consultar_horas_equipo.md)
