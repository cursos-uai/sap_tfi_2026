# Índice — Casos de uso SiCheck

> Especificaciones en formato ICONIX (plantilla CU-VEN-001 del curso).  
> Voz activa · boundaries y entidades de dominio por nombre.

| ID | Nombre | Paquete | Estado |
|----|--------|---------|--------|
| [CU-AUTH-001](./cu_auth_001_validar_sesion.md) | Validar sesión | Autenticación | ✅ |
| [CU-AUTH-002](./cu_auth_002_iniciar_sesion.md) | Iniciar sesión | Autenticación | ✅ |
| [CU-AUTH-003](./cu_auth_003_cerrar_sesion.md) | Cerrar sesión | Autenticación | ✅ |
| [CU-GPS-001](./cu_gps_001_validar_ubicacion.md) | Validar ubicación GPS | Fichada | ✅ |
| [CU-FIC-001](./cu_fic_001_registrar_check_in.md) | Registrar check-in | Fichada · **CORE** | ✅ |
| [CU-FIC-002](./cu_fic_002_registrar_check_out.md) | Registrar check-out | Fichada · **CORE** | ✅ |
| [CU-FIC-003](./cu_fic_003_consultar_estado_jornada.md) | Consultar estado jornada | Fichada | ✅ |
| [CU-FACE-001](./cu_face_001_verificar_identidad_facial.md) | Verificar identidad facial | Obligatorio · <<include>> FIC-001 / KIO-002 · enrol en login | ✅ |
| [CU-KIO-001](./cu_kio_001_administrar_kiosco.md) | Administrar kiosco de sede | Kiosco | ✅ |
| [CU-KIO-002](./cu_kio_002_fichar_en_kiosco.md) | Fichar en kiosco | Kiosco | ✅ |
| [CU-MCP-001](./cu_mcp_001_autorizar_conector_claude.md) | Autorizar conector Claude | MCP / Asistente | ✅ |
| [CU-MCP-002](./cu_mcp_002_consultar_asistencia_via_asistente.md) | Consultar asistencia vía asistente | MCP / Asistente | ✅ |
| [CU-CFG-001](./cu_cfg_001_administrar_empresas.md) | Administrar empresas | Configuración | ✅ |
| [CU-CFG-002](./cu_cfg_002_administrar_sedes.md) | Administrar sedes | Configuración | ✅ |
| [CU-CFG-003](./cu_cfg_003_administrar_contratos_turnos.md) | Administrar contratos y turnos | Configuración | ✅ |
| [CU-CFG-004](./cu_cfg_004_administrar_empleados.md) | Administrar empleados | Configuración | ✅ |
| [CU-CFG-005](./cu_cfg_005_asignar_sedes_turnos.md) | Asignar sedes y turnos | Configuración | ✅ |
| [CU-CFG-006](./cu_cfg_006_asignar_supervisores.md) | Asignar supervisores | Configuración | ✅ |
| [CU-SUP-001](./cu_sup_001_ver_tablero_dia.md) | Ver tablero del día | Supervisión · **CORE** | ✅ |
| [CU-SUP-002](./cu_sup_002_exportar_reportes.md) | Exportar reportes | Supervisión | ✅ |
| [CU-SUP-003](./cu_sup_003_consultar_dispositivos.md) | Consultar dispositivos | Supervisión | ✅ |
| [CU-SUP-004](./cu_sup_004_forzar_check_out.md) | Forzar check-out de empleado | Supervisión | ✅ |
| [CU-SUP-005](./cu_sup_005_consultar_horas_equipo.md) | Horas / Pre-liq (solapas; Editar → SUP-006) | Supervisión · **CORE** | ✅ |
| [CU-SUP-006](./cu_sup_006_revisar_inconsistencias_corregir_fichadas.md) | Anomalías + Doc/IA/historial + corregir (también desde Horas) | Supervisión · **CORE** | ✅ |
| [CU-MSG-001](./cu_msg_001_enviar_mensaje_directo.md) | Enviar mensaje directo | Mensajería | ✅ |
| [CU-MSG-002](./cu_msg_002_enviar_comunicado.md) | Enviar comunicado | Mensajería | ✅ |
| [CU-NOV-001](./cu_nov_001_cargar_novedad.md) | Cargar novedad / documento | Novedades | ✅ |
| [CU-NOV-002](./cu_nov_002_resolver_novedad.md) | Aprobar o rechazar novedad | Novedades | ✅ |

**Total:** 28 CU especificados + satélites CORE (FIC-01x / SUP-01x) en [`cu_satelites_core_include_extend.md`](./cu_satelites_core_include_extend.md).  
**Diagramas CU:** overview `D-CU-GEN-001` · **include/extend 5+5 CORE** `D-CU-CORE-001` (`d_cu_core_include_extend.puml`).  
**CORE (diseño CDR):** ver [`../00_core_tp.md`](../00_core_tp.md) — FIC-001, FIC-002, SUP-001, SUP-005, SUP-006.  
**Kiosco / Novedades / MCP:** fuera de CORE CDR (producto implementado; sin CDR completo). MCP reutiliza lectura de SUP-001/005; no ficha.
